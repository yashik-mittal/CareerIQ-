
package com.careerintelligence.career_backend;

import com.careerintelligence.career_backend.repository.AppUserRepository;
import com.careerintelligence.career_backend.repository.ResumeAnalysisRepository;

import tools.jackson.databind.JsonNode;
import tools.jackson.databind.ObjectMapper;

import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.security.core.Authentication;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/history")
@CrossOrigin(origins = "http://localhost:5173")
public class ResumeAnalysisHistoryController {

    private final ResumeAnalysisRepository repository;
    private final AppUserRepository appUserRepository;
    private final ObjectMapper objectMapper;

    public ResumeAnalysisHistoryController(
            ResumeAnalysisRepository repository,
            AppUserRepository appUserRepository,
            ObjectMapper objectMapper) {

        this.repository = repository;
        this.appUserRepository = appUserRepository;
        this.objectMapper = objectMapper;
    }

    // SAVE ANALYSIS FOR THE AUTHENTICATED USER
    @PostMapping
    public ResponseEntity<?> saveAnalysis(
            @RequestBody JsonNode analysisData,
            Authentication authentication) {

        try {
            if (analysisData == null || analysisData.isEmpty()) {
                return ResponseEntity.badRequest()
                        .body("Analysis data is required.");
            }

            String email = authentication.getName();

            AppUser user = appUserRepository.findByEmail(email)
                    .orElse(null);

            if (user == null) {
                return ResponseEntity.status(HttpStatus.UNAUTHORIZED)
                        .body("Authenticated user not found.");
            }

            ResumeAnalysis analysis = new ResumeAnalysis();

            analysis.setUser(user);

            analysis.setFilename(
                    analysisData.path("filename")
                            .asString("Unknown Resume")
            );

            analysis.setTotalSkills(
                    analysisData.path("total_skills").asInt(0)
            );

            analysis.setExtractedSkills(
                    objectMapper.writeValueAsString(
                            analysisData.path("extracted_skills")
                    )
            );

            analysis.setAnalysisResult(
                    objectMapper.writeValueAsString(analysisData)
            );

            JsonNode bestMatch = analysisData.path("best_match");

            if (bestMatch.isMissingNode() || bestMatch.isNull()) {
                bestMatch = analysisData
                        .path("career_recommendations")
                        .path(0);
            }

            analysis.setBestMatchRole(
                    bestMatch.path("job_role")
                            .asString("Not available")
            );

            JsonNode percentage =
                    bestMatch.path("match_percentage");

            if (percentage.isNumber()) {
                analysis.setMatchPercentage(
                        percentage.asDouble()
                );
            }

            ResumeAnalysis saved = repository.save(analysis);

            return ResponseEntity.ok(saved);

        } catch (Exception error) {
            error.printStackTrace();

            return ResponseEntity.internalServerError()
                    .body("Could not save analysis.");
        }
    }

    // GET ONLY THE AUTHENTICATED USER'S HISTORY
    @GetMapping
    public ResponseEntity<?> getAllHistory(
            Authentication authentication) {

        String email = authentication.getName();

        List<ResumeAnalysis> history =
                repository.findAllByUser_EmailOrderByAnalyzedAtDesc(
                        email
                );

        return ResponseEntity.ok(history);
    }

    // GET ONE RECORD ONLY IF IT BELONGS TO THE AUTHENTICATED USER
    @GetMapping("/{id}")
    public ResponseEntity<?> getAnalysisById(
            @PathVariable Long id,
            Authentication authentication) {

        String email = authentication.getName();

        return repository.findByIdAndUser_Email(id, email)
                .<ResponseEntity<?>>map(ResponseEntity::ok)
                .orElse(ResponseEntity.notFound().build());
    }

    // DELETE ONLY THE AUTHENTICATED USER'S RECORD
    @DeleteMapping("/{id}")
    public ResponseEntity<?> deleteAnalysis(
            @PathVariable Long id,
            Authentication authentication) {

        String email = authentication.getName();

        ResumeAnalysis analysis = repository
                .findByIdAndUser_Email(id, email)
                .orElse(null);

        if (analysis == null) {
            return ResponseEntity.notFound().build();
        }

        repository.delete(analysis);

        return ResponseEntity.ok(
                "Analysis deleted successfully."
        );
    }
}
