
package com.careerintelligence.career_backend.controller;

import com.careerintelligence.career_backend.AppUser;
import com.careerintelligence.career_backend.dto.ChangePasswordRequest;
import com.careerintelligence.career_backend.dto.ProfileUpdateRequest;
import com.careerintelligence.career_backend.repository.AppUserRepository;

import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.security.core.Authentication;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.web.bind.annotation.*;

import java.util.HashMap;
import java.util.Map;

@RestController
@RequestMapping("/api/profile")
public class ProfileController {

    private final AppUserRepository appUserRepository;
    private final PasswordEncoder passwordEncoder;

    public ProfileController(
            AppUserRepository appUserRepository,
            PasswordEncoder passwordEncoder) {

        this.appUserRepository = appUserRepository;
        this.passwordEncoder = passwordEncoder;
    }

    // GET LOGGED-IN USER PROFILE
    @GetMapping
    public ResponseEntity<?> getProfile(Authentication authentication) {

        AppUser user = findAuthenticatedUser(authentication);

        if (user == null) {
            return ResponseEntity.status(HttpStatus.UNAUTHORIZED)
                    .body("User not found.");
        }

        return ResponseEntity.ok(createProfileResponse(user));
    }

    // UPDATE USER FULL NAME
    @PutMapping
    public ResponseEntity<?> updateProfile(
            @RequestBody ProfileUpdateRequest request,
            Authentication authentication) {

        if (request.getFullName() == null ||
                request.getFullName().trim().isEmpty()) {

            return ResponseEntity.badRequest()
                    .body("Full name is required.");
        }

        String fullName = request.getFullName().trim();

        if (fullName.length() > 100) {
            return ResponseEntity.badRequest()
                    .body("Full name cannot exceed 100 characters.");
        }

        AppUser user = findAuthenticatedUser(authentication);

        if (user == null) {
            return ResponseEntity.status(HttpStatus.UNAUTHORIZED)
                    .body("User not found.");
        }

        user.setFullName(fullName);

        AppUser updatedUser = appUserRepository.save(user);

        return ResponseEntity.ok(createProfileResponse(updatedUser));
    }

    // CHANGE USER PASSWORD
    @PutMapping("/change-password")
    public ResponseEntity<?> changePassword(
            @RequestBody ChangePasswordRequest request,
            Authentication authentication) {

        if (request.getCurrentPassword() == null ||
                request.getCurrentPassword().isEmpty() ||
                request.getNewPassword() == null ||
                request.getNewPassword().isEmpty()) {

            return ResponseEntity.badRequest()
                    .body("Current password and new password are required.");
        }

        if (request.getNewPassword().length() < 8) {
            return ResponseEntity.badRequest()
                    .body("New password must contain at least 8 characters.");
        }

        AppUser user = findAuthenticatedUser(authentication);

        if (user == null) {
            return ResponseEntity.status(HttpStatus.UNAUTHORIZED)
                    .body("User not found.");
        }

        boolean passwordMatches = passwordEncoder.matches(
                request.getCurrentPassword(),
                user.getPasswordHash()
        );

        if (!passwordMatches) {
            return ResponseEntity.status(HttpStatus.BAD_REQUEST)
                    .body("Current password is incorrect.");
        }

        if (passwordEncoder.matches(
                request.getNewPassword(),
                user.getPasswordHash())) {

            return ResponseEntity.badRequest()
                    .body("New password must be different from current password.");
        }

        user.setPasswordHash(
                passwordEncoder.encode(request.getNewPassword())
        );

        appUserRepository.save(user);

        Map<String, String> response = new HashMap<>();
        response.put("status", "success");
        response.put("message", "Password changed successfully.");

        return ResponseEntity.ok(response);
    }

    // FIND AUTHENTICATED USER
    private AppUser findAuthenticatedUser(Authentication authentication) {

        if (authentication == null) {
            return null;
        }

        return appUserRepository.findByEmail(authentication.getName())
                .orElse(null);
    }

    // RETURN SAFE PROFILE DATA
    private Map<String, Object> createProfileResponse(AppUser user) {

        Map<String, Object> response = new HashMap<>();

        response.put("id", user.getId());
        response.put("fullName", user.getFullName());
        response.put("email", user.getEmail());
        response.put("createdAt", user.getCreatedAt());

        return response;
    }
}
