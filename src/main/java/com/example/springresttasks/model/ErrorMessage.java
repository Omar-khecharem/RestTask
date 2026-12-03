package com.example.springresttasks.model;

public class ErrorMessage {

    private String code;
    private String detail;

    public ErrorMessage() {
    }

    public ErrorMessage(String code, String detail) {
        this.code = code;
        this.detail = detail;
    }

    public String getCode() {
        return code;
    }

    public void setCode(String code) {
        this.code = code;
    }

    public String getDetail() {
        return detail;
    }

    public void setDetail(String detail) {
        this.detail = detail;
    }
}
