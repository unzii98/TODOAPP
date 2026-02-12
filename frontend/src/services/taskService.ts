const API_URL = 'http://localhost:8000';

function authHeader() {
  // First try to get token from localStorage
  let token = localStorage.getItem('token');
  
  // If not in localStorage, try to get from user object in localStorage
  if (!token) {
    const storedUser = localStorage.getItem('user');
    if (storedUser) {
      try {
        const user = JSON.parse(storedUser);
        token = user.token;
      } catch (error) {
        console.error('Failed to get token from user object', error);
      }
    }
  }
  
  return {
    Authorization: `Bearer ${token}`,
    'Content-Type': 'application/json',
  };
}

export const taskService = {
  async getAllTasks() {
    const res = await fetch(`${API_URL}/todos`, {
      headers: authHeader(),
    });
    return res.json();
  },

  async createTask(data: any) {
    // Convert dates to ISO strings if they exist
    const processedData = {
      ...data,
      createdAt: data.createdAt instanceof Date ? data.createdAt.toISOString() : data.createdAt,
      updatedAt: data.updatedAt instanceof Date ? data.updatedAt.toISOString() : data.updatedAt,
      completedAt: data.completedAt instanceof Date ? data.completedAt.toISOString() : data.completedAt,
    };
    
    const res = await fetch(`${API_URL}/todos`, {
      method: 'POST',
      headers: authHeader(),
      body: JSON.stringify(processedData),
    });
    return res.json();
  },

  async toggleTaskCompletion(id: string) {
    const res = await fetch(`${API_URL}/todos/${id}/toggle`, {
      method: 'PATCH',
      headers: authHeader(),
    });
    return res.json();
  },

  async deleteTask(id: string) {
    await fetch(`${API_URL}/todos/${id}`, {
      method: 'DELETE',
      headers: authHeader(),
    });
  },
};
