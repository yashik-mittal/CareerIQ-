
package com.careerintelligence.career_backend.controller;

import com.careerintelligence.career_backend.AppUser;
import com.careerintelligence.career_backend.dto.LoginRequest;
import com.careerintelligence.career_backend.dto.RegisterRequest;
import com.careerintelligence.career_backend.repository.AppUserRepository;
import com.careerintelligence.career_backend.security.JwtService;

import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.web.bind.annotation.*;

import java.util.HashMap;
import java.util.Locale;
import java.util.Map;

@RestController
@RequestMapping("/api/auth")
@CrossOrigin(origins = "http://localhost:5173")
public class AuthController {

    private final AppUserRepository appUserRepository;
    private final PasswordEncoder passwordEncoder;
    private final JwtService jwtService;

    public AuthController(
            AppUserRepository appUserRepository,
            PasswordEncoder passwordEncoder,
            JwtService jwtService) {

        this.appUserRepository = appUserRepository;
        this.passwordEncoder = passwordEncoder;
        this.jwtService = jwtService;
    }

    // USER REGISTRATION
    @PostMapping("/register")
    public ResponseEntity<Map<String, Object>> registerUser(
            @RequestBody RegisterRequest request) {

        Map<String, Object> response = new HashMap<>();

        if (request.getFullName() == null ||
                request.getFullName().trim().isEmpty()) {

            response.put("status", "error");
            response.put("message", "Full name is required.");

            return ResponseEntity.badRequest().body(response);
        }

        if (request.getEmail() == null ||
                request.getEmail().trim().isEmpty()) {

            response.put("status", "error");
            response.put("message", "Email is required.");

            return ResponseEntity.badRequest().body(response);
        }

        if (request.getPassword() == null ||
                request.getPassword().length() < 8) {

            response.put("status", "error");
            response.put("message",
                    "Password must contain at least 8 characters.");

            return ResponseEntity.badRequest().body(response);
        }

        String fullName = request.getFullName().trim();

        String email = request.getEmail()
                .trim()
                .toLowerCase(Locale.ROOT);

        String emailPattern =
                "^[A-Za-z0-9+_.-]+@[A-Za-z0-9.-]+$";

        if (!email.matches(emailPattern)) {

            response.put("status", "error");
            response.put("message",
                    "Please enter a valid email address.");

            return ResponseEntity.badRequest().body(response);
        }

        if (appUserRepository.existsByEmail(email)) {

            response.put("status", "error");
            response.put("message",
                    "Email is already registered.");

            return ResponseEntity.status(HttpStatus.CONFLICT)
                    .body(response);
        }

        AppUser user = new AppUser();

        user.setFullName(fullName);
        user.setEmail(email);

        user.setPasswordHash(
                passwordEncoder.encode(request.getPassword())
        );

        AppUser savedUser = appUserRepository.save(user);

        response.put("status", "success");
        response.put("message", "Registration successful!");
        response.put("userId", savedUser.getId());
        response.put("fullName", savedUser.getFullName());
        response.put("email", savedUser.getEmail());
        response.put("createdAt", savedUser.getCreatedAt());

        return ResponseEntity.status(HttpStatus.CREATED)
                .body(response);
    }

    // USER LOGIN WITH JWT
    @PostMapping("/login")
    public ResponseEntity<Map<String, Object>> loginUser(
            @RequestBody LoginRequest request) {

        Map<String, Object> response = new HashMap<>();

        // 1. Validate input
        if (request.getEmail() == null ||
                request.getEmail().trim().isEmpty() ||
                request.getPassword() == null ||
                request.getPassword().isEmpty()) {

            response.put("status", "error");
            response.put("message",
                    "Email and password are required.");

            return ResponseEntity.badRequest().body(response);
        }

        // 2. Normalize email
        String email = request.getEmail()
                .trim()
                .toLowerCase(Locale.ROOT);

        // 3. Find user
        AppUser user = appUserRepository.findByEmail(email)
                .orElse(null);

        if (user == null) {

            response.put("status", "error");
            response.put("message",
                    "Invalid email or password.");

            return ResponseEntity.status(HttpStatus.UNAUTHORIZED)
                    .body(response);
        }

        // 4. Verify password
        boolean passwordMatches = passwordEncoder.matches(
                request.getPassword(),
                user.getPasswordHash()
        );

        if (!passwordMatches) {

            response.put("status", "error");
            response.put("message",
                    "Invalid email or password.");

            return ResponseEntity.status(HttpStatus.UNAUTHORIZED)
                    .body(response);
        }

        // 5. Generate JWT token
        String token = jwtService.generateToken(user.getEmail());

        // 6. Return successful login response
        response.put("status", "success");
        response.put("message", "Login successful!");
        response.put("userId", user.getId());
        response.put("fullName", user.getFullName());
        response.put("email", user.getEmail());
        response.put("token", token);
        response.put("tokenType", "Bearer");

        return ResponseEntity.ok(response);
    }
}
