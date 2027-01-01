
package com.careerintelligence.career_backend.repository;

import com.careerintelligence.career_backend.ResumeAnalysis;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import java.util.List;
import java.util.Optional;

@Repository
public interface ResumeAnalysisRepository
        extends JpaRepository<ResumeAnalysis, Long> {

    // Get only the logged-in user's history.
    List<ResumeAnalysis> findAllByUser_EmailOrderByAnalyzedAtDesc(
            String email
    );

    // Find one record only if it belongs to the logged-in user.
    Optional<ResumeAnalysis> findByIdAndUser_Email(
            Long id,
            String email
    );

    // Search filenames only within the logged-in user's records.
    List<ResumeAnalysis>
    findByUser_EmailAndFilenameContainingIgnoreCaseOrderByAnalyzedAtDesc(
            String email,
            String filename
    );
}
