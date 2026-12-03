package com.example.springresttasks.model;

public class Task {

    private int id = 0;
    private String titre;
    private boolean fait;

    public Task() {
    }

    public Task(int id, String titre, boolean fait) {
        this.id = id;
        this.titre = titre;
        this.fait = fait;
    }

    public int getId() {
        return id;
    }

    public void setId(int id) {
        this.id = id;
    }

    public String getTitre() {
        return titre;
    }

    public void setTitre(String titre) {
        this.titre = titre;
    }

    public boolean isFait() {
        return fait;
    }

    public void setFait(boolean fait) {
        this.fait = fait;
    }
}
