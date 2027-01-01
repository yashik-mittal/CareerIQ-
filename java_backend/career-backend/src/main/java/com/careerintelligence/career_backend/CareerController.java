
package com.careerintelligence.career_backend;

import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;

import java.util.HashMap;
import java.util.Map;

@RestController
public class CareerController {

    @GetMapping("/")
    public Map<String, String> home() {

        Map<String, String> response = new HashMap<>();

        response.put("project", "Career Intelligence Platform");
        response.put("backend", "Java Spring Boot");
        response.put("status", "Running");
        response.put("message", "Welcome to Career Intelligence Platform!");

        return response;
    }

    @GetMapping("/api/health")
    public Map<String, String> health() {

        Map<String, String> response = new HashMap<>();

        response.put("status", "Healthy");
        response.put("service", "Java Backend");
        response.put("message", "Java API is working properly!");

        return response;
    }
}
