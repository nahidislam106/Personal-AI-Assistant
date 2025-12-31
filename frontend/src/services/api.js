import axios from 'axios';

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Chat API
export const sendChatMessage = async (message) => {
  try {
    const response = await api.post('/api/chat', { message });
    return response.data;
  } catch (error) {
    console.error('Error sending chat message:', error);
    throw error;
  }
};

// Profile API
export const getProfile = async () => {
  try {
    const response = await api.get('/api/profile');
    return response.data;
  } catch (error) {
    if (error.response?.status === 404) {
      return null;
    }
    throw error;
  }
};

export const createOrUpdateProfile = async (profileData) => {
  try {
    const response = await api.post('/api/profile', profileData);
    return response.data;
  } catch (error) {
    console.error('Error creating/updating profile:', error);
    throw error;
  }
};

// Education API
export const getEducation = async () => {
  try {
    const response = await api.get('/api/education');
    return response.data;
  } catch (error) {
    console.error('Error fetching education:', error);
    throw error;
  }
};

export const createEducation = async (educationData) => {
  try {
    const response = await api.post('/api/education', educationData);
    return response.data;
  } catch (error) {
    console.error('Error creating education:', error);
    throw error;
  }
};

// Projects API
export const getProjects = async () => {
  try {
    const response = await api.get('/api/projects');
    return response.data;
  } catch (error) {
    console.error('Error fetching projects:', error);
    throw error;
  }
};

export const createProject = async (projectData) => {
  try {
    const response = await api.post('/api/projects', projectData);
    return response.data;
  } catch (error) {
    console.error('Error creating project:', error);
    throw error;
  }
};

// Skills API
export const getSkills = async () => {
  try {
    const response = await api.get('/api/skills');
    return response.data;
  } catch (error) {
    console.error('Error fetching skills:', error);
    throw error;
  }
};

export const createSkill = async (skillData) => {
  try {
    const response = await api.post('/api/skills', skillData);
    return response.data;
  } catch (error) {
    console.error('Error creating skill:', error);
    throw error;
  }
};

// Notes API
export const getNotes = async () => {
  try {
    const response = await api.get('/api/notes');
    return response.data;
  } catch (error) {
    console.error('Error fetching notes:', error);
    throw error;
  }
};

export const createNote = async (noteData) => {
  try {
    const response = await api.post('/api/notes', noteData);
    return response.data;
  } catch (error) {
    console.error('Error creating note:', error);
    throw error;
  }
};

// Index rebuild
export const rebuildIndex = async () => {
  try {
    const response = await api.post('/api/rebuild-index');
    return response.data;
  } catch (error) {
    console.error('Error rebuilding index:', error);
    throw error;
  }
};

export default api;
