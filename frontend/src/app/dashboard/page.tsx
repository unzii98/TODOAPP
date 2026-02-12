'use client';

import { useEffect, useState } from 'react';
import { useRouter } from 'next/navigation';
import { useAuth } from '@/contexts/AuthContext';
import AddTaskForm from '@/components/AddTaskForm';
import TaskList from '@/components/TaskList';
import { Task } from '@/utils/types';
import { taskService } from '@/services/taskService';

export default function DashboardPage() {
  const router = useRouter();
  const { user, logout, loading: authLoading } = useAuth();
  const [tasks, setTasks] = useState<Task[]>([]);
  const [loading, setLoading] = useState(true);

  // 🔐 AUTH CHECK
  useEffect(() => {
    if (!authLoading && !user) {
      router.push('/login');
      return;
    }

    if (user) {
      loadTasks();
    }
  }, [user, authLoading]);

  const loadTasks = async () => {
    try {
      const data = await taskService.getAllTasks();
      // Ensure all tasks have proper date objects
      const tasksWithDates = data.map((task: any) => ({
        ...task,
        createdAt: task.createdAt instanceof Date ? task.createdAt : new Date(task.createdAt),
        updatedAt: task.updatedAt instanceof Date ? task.updatedAt : new Date(task.updatedAt),
        ...(task.completedAt && { completedAt: task.completedAt instanceof Date ? task.completedAt : new Date(task.completedAt) })
      }));
      setTasks(tasksWithDates);
    } catch (err) {
      console.error('Failed to load tasks:', err);
      alert('Failed to load tasks');
    } finally {
      setLoading(false);
    }
  };

  const handleAddTask = async (taskData: any) => {
    try {
      const newTask = await taskService.createTask(taskData);
      // Ensure the returned task has proper date objects
      const taskWithDates = {
        ...newTask,
        createdAt: newTask.createdAt instanceof Date ? newTask.createdAt : new Date(newTask.createdAt),
        updatedAt: newTask.updatedAt instanceof Date ? newTask.updatedAt : new Date(newTask.updatedAt),
        ...(newTask.completedAt && { completedAt: newTask.completedAt instanceof Date ? newTask.completedAt : new Date(newTask.completedAt) })
      };
      setTasks(prev => [taskWithDates, ...prev]);
    } catch (error) {
      console.error('Failed to add task:', error);
      alert('Failed to add task. Please try again.');
    }
  };

  const handleToggleComplete = async (id: string) => {
    try {
      const updated = await taskService.toggleTaskCompletion(id);
      // Ensure the returned task has proper date objects
      const taskWithDates = {
        ...updated,
        createdAt: updated.createdAt instanceof Date ? updated.createdAt : new Date(updated.createdAt),
        updatedAt: updated.updatedAt instanceof Date ? updated.updatedAt : new Date(updated.updatedAt),
        ...(updated.completedAt && { completedAt: updated.completedAt instanceof Date ? updated.completedAt : new Date(updated.completedAt) })
      };
      setTasks(prev => prev.map(t => t.id === id ? taskWithDates : t));
    } catch (error) {
      console.error('Failed to toggle task completion:', error);
      alert('Failed to update task. Please try again.');
    }
  };

  const handleDeleteTask = async (id: string) => {
    try {
      await taskService.deleteTask(id);
      setTasks(prev => prev.filter(t => t.id !== id));
    } catch (error) {
      console.error('Failed to delete task:', error);
      alert('Failed to delete task. Please try again.');
    }
  };

  if (loading || authLoading) {
    return <p className="p-6">Loading...</p>;
  }

  return (
    <div className="p-6 max-w-4xl mx-auto">

      <div className="flex justify-between items-center mb-6">
        <h1 className="text-2xl font-bold">Dashboard</h1>
        <button
          onClick={logout}
          className="px-4 py-2 bg-red-500 text-white rounded"
        >
          Logout
        </button>
      </div>

      <AddTaskForm onAddTask={handleAddTask} />

      <TaskList
        tasks={tasks}
        onToggleComplete={handleToggleComplete}
        onDelete={handleDeleteTask}
        onEdit={() => {}}
      />
    </div>
  );
}
