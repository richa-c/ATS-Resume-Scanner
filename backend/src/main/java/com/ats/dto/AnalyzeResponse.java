package com.ats.dto;

import com.fasterxml.jackson.annotation.JsonAlias;
import com.fasterxml.jackson.annotation.JsonProperty;

import java.util.List;

public class AnalyzeResponse {

    @JsonProperty("atsScore")
    @JsonAlias("ats_score")
    private Double atsScore;

    private String grade;

    private String recommendation;

    @JsonProperty("semanticSimilarity")
    @JsonAlias("semantic_similarity")
    private Double semanticSimilarity;

    @JsonProperty("skillMatch")
    @JsonAlias("skill_match")
    private Double skillMatch;

    @JsonProperty("matchedSkills")
    @JsonAlias("matched_skills")
    private List<String> matchedSkills;

    @JsonProperty("missingSkills")
    @JsonAlias("missing_skills")
    private List<String> missingSkills;

    public Double getAtsScore() {
        return atsScore;
    }

    public void setAtsScore(Double atsScore) {
        this.atsScore = atsScore;
    }

    public String getGrade() {
        return grade;
    }

    public void setGrade(String grade) {
        this.grade = grade;
    }

    public String getRecommendation() {
        return recommendation;
    }

    public void setRecommendation(
            String recommendation) {
        this.recommendation =
            recommendation;
    }

    public Double getSemanticSimilarity() {
        return semanticSimilarity;
    }

    public void setSemanticSimilarity(
            Double semanticSimilarity) {
        this.semanticSimilarity =
            semanticSimilarity;
    }

    public Double getSkillMatch() {
        return skillMatch;
    }

    public void setSkillMatch(
            Double skillMatch) {
        this.skillMatch = skillMatch;
    }

    public List<String> getMatchedSkills() {
        return matchedSkills;
    }

    public void setMatchedSkills(
            List<String> matchedSkills) {
        this.matchedSkills =
            matchedSkills;
    }

    public List<String> getMissingSkills() {
        return missingSkills;
    }

    public void setMissingSkills(
            List<String> missingSkills) {
        this.missingSkills =
            missingSkills;
    }
}