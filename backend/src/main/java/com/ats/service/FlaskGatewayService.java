package com.ats.service;

import com.ats.dto.AnalyzeRequest;
import com.ats.dto.AnalyzeResponse;

import org.springframework.core.io.ByteArrayResource;

import org.springframework.http.HttpEntity;
import org.springframework.http.HttpHeaders;
import org.springframework.http.MediaType;

import org.springframework.stereotype.Service;

import org.springframework.util.LinkedMultiValueMap;
import org.springframework.util.MultiValueMap;

import org.springframework.web.client.RestTemplate;

import org.springframework.web.multipart.MultipartFile;

@Service
public class FlaskGatewayService {

    private final RestTemplate restTemplate;

    private static final String FLASK_BASE =
        "http://localhost:5001";

    public FlaskGatewayService(
            RestTemplate restTemplate) {

        this.restTemplate =
            restTemplate;
    }

    /**
     * Forward a text-based analyze request
     * to Flask /analyze.
     */
    public AnalyzeResponse analyze(
            AnalyzeRequest request) {

        return restTemplate.postForObject(

            FLASK_BASE + "/analyze",

            request,

            AnalyzeResponse.class
        );
    }

    /**
     * Forward a PDF file + job description
     * to Flask /upload-pdf as multipart/form-data.
     *
     * The response JSON from Flask contains
     * native Python types (numpy already converted
     * on the Flask side), so Jackson deserializes
     * cleanly into AnalyzeResponse.
     */
    public AnalyzeResponse uploadPdf(
            MultipartFile file,
            String jobDescription) {

        try {

            // -- Build multipart body --
            HttpHeaders headers = new HttpHeaders();

            headers.setContentType(
                MediaType.MULTIPART_FORM_DATA
            );

            MultiValueMap<String, Object> body =
                new LinkedMultiValueMap<>();

            // Wrap file bytes as a Resource so
            // RestTemplate sends it as a file part
            ByteArrayResource fileResource =
                new ByteArrayResource(
                    file.getBytes()
                ) {
                    @Override
                    public String getFilename() {
                        return file
                            .getOriginalFilename();
                    }
                };

            body.add("file", fileResource);

            body.add(
                "job_description",
                jobDescription
            );

            HttpEntity<MultiValueMap<String, Object>>
                requestEntity = new HttpEntity<>(
                    body, headers
                );

            // -- POST to Flask --
            return restTemplate.postForObject(

                FLASK_BASE + "/upload-pdf",

                requestEntity,

                AnalyzeResponse.class
            );

        } catch (Exception e) {

            throw new RuntimeException(
                "Failed to forward PDF to "
                + "Flask ML service: "
                + e.getMessage(),
                e
            );
        }
    }
}