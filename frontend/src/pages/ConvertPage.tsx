import { useState, useEffect, useCallback } from 'react'
import { Card, Button, Select, Image, Spin, message, Space } from 'antd'
import { PictureOutlined } from '@ant-design/icons'
import { listDocuments, convertDocument, DocumentInfo, ConversionResult } from '../api/client'

export default function ConvertPage() {
  const [docs, setDocs] = useState<DocumentInfo[]>([])
  const [selectedId, setSelectedId] = useState<string | null>(null)
  const [result, setResult] = useState<ConversionResult | null>(null)
  const [converting, setConverting] = useState(false)

  const fetchDocs = useCallback(async () => {
    try {
      setDocs(await listDocuments())
    } catch {
      message.error('获取文档列表失败')
    }
  }, [])

  useEffect(() => { fetchDocs() }, [fetchDocs])

  const editableDocs = docs.filter(d => d.file_type === 'xlsx' || d.file_type === 'docx')

  const handleConvert = async () => {
    if (!selectedId) return
    setConverting(true)
    setResult(null)
    try {
      const res = await convertDocument(selectedId)
      setResult(res)
      if (res.status === 'completed') {
        message.success('转换完成')
      } else {
        message.error(res.error_message || '转换失败')
      }
    } catch {
      message.error('转换请求失败')
    } finally {
      setConverting(false)
    }
  }

  return (
    <div>
      <h2><PictureOutlined /> 格式转换 (Excel/Word → JPEG)</h2>
      <Card style={{ marginBottom: 16 }}>
        <Space>
          <Select
            placeholder="选择要转换的文档"
            style={{ width: 300 }}
            value={selectedId}
            onChange={setSelectedId}
            options={editableDocs.map(d => ({ label: `${d.filename} (${d.file_type})`, value: d.id }))}
          />
          <Button type="primary" onClick={handleConvert} loading={converting} disabled={!selectedId}>
            开始转换
          </Button>
        </Space>
      </Card>

      {result && (
        <Card title="转换结果">
          {result.status === 'completed' ? (
            <div>
              <p>共 {result.image_paths.length} 页</p>
              {result.image_paths.map((path, i) => {
                const filename = path.split('/').pop()
                const url = `http://localhost:9000/documents/${path}`
                return (
                  <div key={i} style={{ marginBottom: 16 }}>
                    <p>第 {i + 1} 页</p>
                    <Image src={url} alt={`page-${i + 1}`} style={{ maxWidth: '100%' }} fallback="data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNkYAAAAAYAAjCB0C8AAAAASUVORK5CYII=" />
                  </div>
                )
              })}
            </div>
          ) : (
            <p style={{ color: '#ff4d4f' }}>转换失败: {result.error_message}</p>
          )}
        </Card>
      )}
    </div>
  )
}
