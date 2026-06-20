package com.ats.controller;

import com.ats.dto.AnalyzeRequest;
import com.ats.dto.AnalyzeResponse;

import com.ats.service.FlaskGatewayService;

import org.springframework.web.bind.annotation.*;

@RestController

@RequestMapping("/api/resume")

public class AnalysisController {

    private final FlaskGatewayService
            flaskGatewayService;

    public AnalysisController(
            FlaskGatewayService
                    flaskGatewayService) {

        this.flaskGatewayService =
            flaskGatewayService;
    }

    @PostMapping("/analyze")

    public AnalyzeResponse analyze(

            @RequestBody
            AnalyzeRequest request) {

        return flaskGatewayService
                .analyze(request);
    }
}