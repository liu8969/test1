import axios from 'axios'

const client = axios.create({
  baseURL: '/api',
  timeout: 30000,
})

export interface DocumentInfo {
  id: string
  filename: string
  file_type: string
  storage_path: string
  created_at: string
  updated_at: string
}

export interface RecognitionResult {
  id: string
  document_id: string
  contract_numbers: string[]
  customs_numbers: string[]
  error_message: string | null
}

export interface ConversionResult {
  task_id: string
  status: string
  image_paths: string[]
  error_message: string | null
}

export async function uploadDocument(file: File): Promise<DocumentInfo> {
  const form = new FormData()
  form.append('file', file)
  const { data } = await client.post('/documents/upload', form)
  return data
}

export async function listDocuments(): Promise<DocumentInfo[]> {
  const { data } = await client.get('/documents')
  return data.documents
}

export async function getDocument(id: string): Promise<DocumentInfo> {
  const { data } = await client.get(`/documents/${id}`)
  return data
}

export async function deleteDocument(id: string): Promise<void> {
  await client.delete(`/documents/${id}`)
}

export async function getDownloadUrl(id: string): Promise<string> {
  return `/api/documents/${id}/download`
}

export async function loadContent(id: string): Promise<any> {
  const { data } = await client.get(`/documents/${id}/content`)
  return data
}

export async function saveContent(id: string, content: any): Promise<void> {
  await client.put(`/documents/${id}/content`, content)
}

export async function convertDocument(id: string): Promise<ConversionResult> {
  const { data } = await client.post('/conversions', null, { params: { document_id: id } })
  return data
}

export async function recognizePdf(id: string): Promise<RecognitionResult> {
  const { data } = await client.post('/recognitions', null, { params: { document_id: id } })
  return data
}
