export interface MetArtwork {
  objectID: number;
  title: string;
  artistDisplayName: string;
  primaryImage: string;
  primaryImageSmall: string;
  department: string;
  objectDate: string;
  medium: string;
  dimensions: string;
  culture: string;
  period: string;
  isPublicDomain: boolean;
  objectURL: string;
}

export interface PaintingsResponse {
  paintings: MetArtwork[];
  total: number;
  department_id: number;
}

export interface Department {
  departmentId: number;
  displayName: string;
}

export interface DepartmentsResponse {
  departments: Department[];
}

export interface AskAgentRequest {
  artwork_id: number;
  question: string;
  agent_type: 'curator' | 'critic';
}

export interface AgentResponse {
  success: boolean;
  agent_type: string;
  artwork: {
    id: number;
    title: string;
    artist: string;
    image: string;
  };
  question: string;
  response: any;
  agent_name: string;
}

export type AgentType = 'curator' | 'critic';
