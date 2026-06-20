package com.ats.controller;

import com.ats.dto.AnalyzeResponse;

import com.ats.service.FlaskGatewayService;

import org.springframework.http.ResponseEntity;

import org.springframework.web.bind.annotation.*;

import org.springframework.web.multipart.MultipartFile;

@RestController

@RequestMapping("/api/resume")

public class ResumeController {

    private final FlaskGatewayService
            flaskGatewayService;

    public ResumeController(
            FlaskGatewayService
                    flaskGatewayService) {

        this.flaskGatewayService =
            flaskGatewayService;
    }

    @PostMapping("/upload")
    public ResponseEntity<AnalyzeResponse>
            uploadResume(

            @RequestParam("file")
            MultipartFile file,

            @RequestParam("jobDescription")
            String jobDescription) {

        AnalyzeResponse response =
            flaskGatewayService.uploadPdf(
                file,
                jobDescription
            );

        return ResponseEntity.ok(response);
    }
}