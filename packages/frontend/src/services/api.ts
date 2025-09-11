import { 
  PaintingsResponse, 
  DepartmentsResponse, 
  AskAgentRequest, 
  AgentResponse,
  MetArtwork 
} from '../types';

const API_BASE = process.env.REACT_APP_API_URL || 'http://localhost:8000';

class ApiService {
  private async request<T>(endpoint: string, options?: RequestInit): Promise<T> {
    const url = `${API_BASE}${endpoint}`;
    
    try {
      const response = await fetch(url, {
        headers: {
          'Content-Type': 'application/json',
          ...options?.headers,
        },
        ...options,
      });

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }

      return await response.json();
    } catch (error) {
      console.error(`API request failed for ${endpoint}:`, error);
      throw error;
    }
  }

  async getDepartments(): Promise<DepartmentsResponse> {
    return this.request<DepartmentsResponse>('/met/departments');
  }

  async getPaintings(
    departmentId: number = 11, 
    limit: number = 20, 
    hasImages: boolean = true
  ): Promise<PaintingsResponse> {
    const params = new URLSearchParams({
      department_id: departmentId.toString(),
      limit: limit.toString(),
      has_images: hasImages.toString(),
    });

    return this.request<PaintingsResponse>(`/met/paintings?${params}`);
  }

  async getArtworkDetails(objectId: number): Promise<MetArtwork> {
    return this.request<MetArtwork>(`/met/artwork/${objectId}`);
  }

  async askAgent(request: AskAgentRequest): Promise<AgentResponse> {
    return this.request<AgentResponse>('/met/ask-agent', {
      method: 'POST',
      body: JSON.stringify(request),
    });
  }
}

export const apiService = new ApiService();
