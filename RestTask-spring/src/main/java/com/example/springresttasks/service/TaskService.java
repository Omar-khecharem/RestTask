package com.example.springresttasks.service;

import com.example.springresttasks.model.Task;
import org.springframework.stereotype.Service;

import java.util.ArrayList;
import java.util.List;
import java.util.Optional;

@Service
public class TaskService {

    // Stockage en mémoire : réinitialisé à chaque redémarrage
    private final List<Task> tasks = new ArrayList<>();
    private int nextId = 1;

    public TaskService() {
        tasks.add(new Task(nextId++, "Acheter du café", false));
    }

    public List<Task> getAll() {
        return tasks;
    }

    public Task add(Task task) {
        task.setId(nextId++);
        tasks.add(task);
        return task;
    }

    public Optional<Task> findById(int id) {
        return tasks.stream().filter(t -> t.getId() == id).findFirst();
    }

    public boolean delete(int id) {
        return tasks.removeIf(t -> t.getId() == id);
    }
}
