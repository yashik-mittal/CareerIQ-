
package com.careerintelligence.career_backend;

import org.springframework.http.MediaType;
import org.springframework.http.HttpHeaders;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;
import org.springframework.web.multipart.MultipartFile;

import java.io.ByteArrayOutputStream;
import java.io.InputStream;
import java.io.OutputStream;
import java.io.IOException;
import java.net.HttpURLConnection;
import java.net.URL;
import java.nio.charset.StandardCharsets;

@RestController
public class PythonServiceController {

    private static final String PYTHON_API = "http://127.0.0.1:8000";

    // -----------------------------------------
    // PYTHON HEALTH CHECK
    // -----------------------------------------

    @GetMapping("/api/python-health")
    public ResponseEntity<String> checkPythonHealth() throws Exception {

        URL url = new URL(PYTHON_API + "/health");

        HttpURLConnection connection =
                (HttpURLConnection) url.openConnection();

        try {
            connection.setRequestMethod("GET");
            connection.setConnectTimeout(10000);
            connection.setReadTimeout(10000);

            int status = connection.getResponseCode();

            String response = readResponse(connection, status);

            return ResponseEntity
                    .status(status)
                    .contentType(MediaType.APPLICATION_JSON)
                    .body(response);

        } finally {
            connection.disconnect();
        }
    }

    // -----------------------------------------
    // RESUME ANALYSIS
    // -----------------------------------------

    @PostMapping(
        value = "/api/analyze-resume",
        consumes = MediaType.MULTIPART_FORM_DATA_VALUE
    )
    public ResponseEntity<String> analyzeResume(
            @RequestParam("file") MultipartFile file) throws Exception {

        System.out.println("\n========== RESUME UPLOAD ==========");

        if (file.isEmpty()) {
            return ResponseEntity.badRequest()
                    .body("{\"error\":\"Uploaded file is empty\"}");
        }

        String filename = file.getOriginalFilename();

        if (filename == null || !filename.toLowerCase().endsWith(".pdf")) {
            return ResponseEntity.badRequest()
                    .body("{\"error\":\"Only PDF files are allowed\"}");
        }

        byte[] pdfBytes = file.getBytes();

        if (pdfBytes.length > 5 * 1024 * 1024) {
            return ResponseEntity.status(413)
                    .body("{\"error\":\"File exceeds 5 MB limit\"}");
        }

        System.out.println("Filename: " + filename);
        System.out.println("File size: " + pdfBytes.length);
        System.out.println("Sending PDF using HttpURLConnection...");

        HttpURLConnection connection = null;

        try {
            URL url = new URL(PYTHON_API + "/analyze-resume-raw");

            connection = (HttpURLConnection) url.openConnection();

            connection.setRequestMethod("POST");
            connection.setDoOutput(true);
            connection.setConnectTimeout(15000);
            connection.setReadTimeout(120000);

            connection.setRequestProperty(
                    "Content-Type",
                    "application/pdf"
            );

            connection.setRequestProperty(
                    "X-Filename",
                    filename.replace("\r", "").replace("\n", "")
            );

            connection.setFixedLengthStreamingMode(pdfBytes.length);

            try (OutputStream output = connection.getOutputStream()) {
                output.write(pdfBytes);
                output.flush();
            }

            System.out.println("PDF bytes written: " + pdfBytes.length);

            int pythonStatus = connection.getResponseCode();

            String pythonResponse = readResponse(
                    connection,
                    pythonStatus
            );

            System.out.println("Python HTTP Status: " + pythonStatus);
            System.out.println("Python Response: " + pythonResponse);
            System.out.println("===================================\n");

            return ResponseEntity
                    .status(pythonStatus)
                    .contentType(MediaType.APPLICATION_JSON)
                    .body(pythonResponse);

        } finally {
            if (connection != null) {
                connection.disconnect();
            }
        }
    }

    // -----------------------------------------
    // DOWNLOAD PDF REPORT
    // -----------------------------------------

    @PostMapping(
        value = "/api/download-report",
        consumes = MediaType.APPLICATION_JSON_VALUE
    )
    public ResponseEntity<byte[]> downloadReport(
            @RequestBody byte[] analysisJson) throws Exception {

        System.out.println("\n========== PDF REPORT REQUEST ==========");

        if (analysisJson == null || analysisJson.length == 0) {
            return ResponseEntity.badRequest()
                    .body("{\"detail\":\"Analysis data is required.\"}"
                            .getBytes(StandardCharsets.UTF_8));
        }

        HttpURLConnection connection = null;

        try {
            URL url = new URL(PYTHON_API + "/download-report");

            connection = (HttpURLConnection) url.openConnection();

            connection.setRequestMethod("POST");
            connection.setDoOutput(true);
            connection.setConnectTimeout(15000);
            connection.setReadTimeout(120000);

            connection.setRequestProperty(
                    "Content-Type",
                    "application/json"
            );

            connection.setRequestProperty(
                    "Accept",
                    "application/pdf"
            );

            connection.setFixedLengthStreamingMode(analysisJson.length);

            // Forward JSON to Python
            try (OutputStream output = connection.getOutputStream()) {
                output.write(analysisJson);
                output.flush();
            }

            System.out.println(
                    "Analysis JSON bytes sent: " + analysisJson.length
            );

            int pythonStatus = connection.getResponseCode();

            // Read the response as raw bytes.
            // This is important because PDF is binary data.
            byte[] responseBytes = readResponseBytes(
                    connection,
                    pythonStatus
            );

            String contentType = connection.getContentType();

            System.out.println("Python HTTP Status: " + pythonStatus);
            System.out.println("Response bytes: " + responseBytes.length);
            System.out.println("Response content type: " + contentType);
            System.out.println("========================================\n");

            if (pythonStatus >= 400) {
                return ResponseEntity
                        .status(pythonStatus)
                        .contentType(MediaType.APPLICATION_JSON)
                        .body(responseBytes);
            }

            return ResponseEntity
                    .ok()
                    .contentType(MediaType.APPLICATION_PDF)
                    .header(
                            HttpHeaders.CONTENT_DISPOSITION,
                            "attachment; filename=\"career_intelligence_report.pdf\""
                    )
                    .body(responseBytes);

        } finally {
            if (connection != null) {
                connection.disconnect();
            }
        }
    }

    // -----------------------------------------
    // READ PYTHON RESPONSE AS TEXT
    // -----------------------------------------

    private String readResponse(
            HttpURLConnection connection,
            int status
    ) throws IOException {

        InputStream responseStream;

        if (status >= 400) {
            responseStream = connection.getErrorStream();
        } else {
            responseStream = connection.getInputStream();
        }

        if (responseStream == null) {
            return "";
        }

        try (
            InputStream input = responseStream;
            ByteArrayOutputStream output = new ByteArrayOutputStream()
        ) {
            byte[] buffer = new byte[4096];
            int bytesRead;

            while ((bytesRead = input.read(buffer)) != -1) {
                output.write(buffer, 0, bytesRead);
            }

            return output.toString(StandardCharsets.UTF_8);
        }
    }

    // -----------------------------------------
    // READ PYTHON RESPONSE AS BINARY
    // -----------------------------------------

    private byte[] readResponseBytes(
            HttpURLConnection connection,
            int status
    ) throws IOException {

        InputStream responseStream;

        if (status >= 400) {
            responseStream = connection.getErrorStream();
        } else {
            responseStream = connection.getInputStream();
        }

        if (responseStream == null) {
            return new byte[0];
        }

        try (
            InputStream input = responseStream;
            ByteArrayOutputStream output = new ByteArrayOutputStream()
        ) {
            byte[] buffer = new byte[4096];
            int bytesRead;

            while ((bytesRead = input.read(buffer)) != -1) {
                output.write(buffer, 0, bytesRead);
            }

            return output.toByteArray();
        }
    }
}
