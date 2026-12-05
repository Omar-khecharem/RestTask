package com.example.springresttasks.controller;

import com.example.springresttasks.model.ErrorMessage;
import com.example.springresttasks.model.Task;
import com.example.springresttasks.service.TaskService;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.security.SecurityRequirement;
import io.swagger.v3.oas.annotations.tags.Tag;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.DeleteMapping;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.PutMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import java.util.List;
import java.util.Optional;

@RestController
@RequestMapping("/api/tasks")
@Tag(name = "Taches", description = "Operations CRUD sur les tâches")
@SecurityRequirement(name = "basicAuth")
public class TaskController {

    private final TaskService taskService;

    public TaskController(TaskService taskService) {
        this.taskService = taskService;
    }

    @GetMapping
    @Operation(summary = "Lister toutes les tâches")
    public List<Task> getAll() {
        return taskService.getAll();
    }

    @PostMapping
    @Operation(summary = "Créer une tâche")
    public ResponseEntity<?> add(@RequestBody Task newTask) {
        if (newTask.getTitre() == null || newTask.getTitre().isBlank()) {
            return ResponseEntity.badRequest()
                    .body(new ErrorMessage("E-002", "Le champ 'titre' est obligatoire."));
        }
        newTask.setId(0);
        return ResponseEntity.status(HttpStatus.CREATED).body(taskService.add(newTask));
    }

    @PutMapping("/{id}")
    @Operation(summary = "Modifier une tâche")
    public ResponseEntity<?> update(@PathVariable("id") int id, @RequestBody Task updatedTask) {
        Optional<Task> found = taskService.findById(id);
        if (found.isEmpty()) {
            return ResponseEntity.status(HttpStatus.NOT_FOUND)
                    .body(new ErrorMessage("E-001", "La tâche avec l'ID " + id + " n'existe pas."));
        }
        if (updatedTask.getTitre() == null || updatedTask.getTitre().isBlank()) {
            return ResponseEntity.badRequest()
                    .body(new ErrorMessage("E-002", "Le champ 'titre' est obligatoire."));
        }
        Task task = found.get();
        task.setTitre(updatedTask.getTitre());
        task.setFait(updatedTask.isFait());
        return ResponseEntity.ok(task);
    }

    @DeleteMapping("/{id}")
    @Operation(summary = "Supprimer une tâche")
    public ResponseEntity<?> delete(@PathVariable("id") int id) {
        if (!taskService.delete(id)) {
            return ResponseEntity.status(HttpStatus.NOT_FOUND)
                    .body(new ErrorMessage("E-001", "La tâche avec l'ID " + id + " n'existe pas."));
        }
        return ResponseEntity.noContent().build();
    }
}
