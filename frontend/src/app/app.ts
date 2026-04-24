import { Component, OnInit } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { FormsModule } from '@angular/forms';
import { CommonModule } from '@angular/common';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './app.html'
})
export class App implements OnInit {

  tasks: any[] = [];
  newTask = '';

  constructor(private http: HttpClient) {}

  ngOnInit() {
    this.loadTasks();
  }

  loadTasks() {
    this.http.get<any[]>('http://localhost:5000/tasks/')
      .subscribe(data => this.tasks = data);
  }

  addTask() {
    this.http.post('http://localhost:5000/tasks/', {
      title: this.newTask,
      description: ''
    }).subscribe(() => {
      this.newTask = '';
      this.loadTasks();
    });
  }

  deleteTask(id: number) {
    this.http.delete(`http://localhost:5000/tasks/${id}`)
      .subscribe(() => this.loadTasks());
  }
}