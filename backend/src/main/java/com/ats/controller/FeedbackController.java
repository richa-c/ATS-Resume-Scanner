package com.ats.controller;

import org.springframework.web.bind.annotation.*;

@RestController

@RequestMapping("/api/feedback")

public class FeedbackController {

    @GetMapping("/{id}")
    public String feedback(
            @PathVariable Long id) {

        return "Feedback module disabled";
    }
}