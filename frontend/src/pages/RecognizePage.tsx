import { useState, useEffect, useCallback } from 'react'
import { Card, Button, Select, Tag, Spin, message, Space, Typography } from 'antd'
import { SearchOutlined, FileTextOutlined } from '@ant-design/icons'
import { listDocuments, recognizePdf, DocumentInfo, RecognitionResult } from '../api/client'

const { Text } = Typography

export default function RecognizePage() {
  const [docs, setDocs] = useState<DocumentInfo[]>([])
  const [selectedId, setSelectedId] = useState<string | null>(null)
  const [result, setResult] = useState<RecognitionResult | null>(null)
  const [recognizing, setRecognizing] = useState(false)

  const fetchDocs = useCallback(async () => {
    try {
      setDocs(await listDocuments())
    } catch {
      message.error('获取文档列表失败')
    }
  }, [])

  useEffect(() => { fetchDocs() }, [fetchDocs])

  const pdfDocs = docs.filter(d => d.file_type === 'pdf')

  const handleRecognize = async () => {
    if (!selectedId) return
    setRecognizing(true)
    setResult(null)
    try {
      const res = await recognizePdf(selectedId)
      setResult(res)
      if (!res.error_message) {
        message.success('识别完成')
      } else {
        message.error(res.error_message)
      }
    } catch {
      message.error('识别请求失败')
    } finally {
      setRecognizing(false)
    }
  }

  return (
    <div>
      <h2><SearchOutlined /> PDF 号码识别</h2>

      <Card style={{ marginBottom: 16 }}>
        <Space>
          <Select
            placeholder="选择要识别的 PDF"
            style={{ width: 300 }}
            value={selectedId}
            onChange={setSelectedId}
            options={pdfDocs.map(d => ({ label: d.filename, value: d.id }))}
            notFoundContent="暂无 PDF 文档，请先上传"
          />
          <Button type="primary" onClick={handleRecognize} loading={recognizing} disabled={!selectedId}>
            开始识别
          </Button>
        </Space>
      </Card>

      {result && (
        <Card title={<><FileTextOutlined /> 识别结果</>}>
          {result.error_message ? (
            <p style={{ color: '#ff4d4f' }}>识别失败: {result.error_message}</p>
          ) : (
            <div>
              <div style={{ marginBottom: 16 }}>
                <Text strong>合同号：</Text>
                {result.contract_numbers.length > 0 ? (
                  result.contract_numbers.map((n, i) => (
                    <Tag color="blue" key={i} style={{ fontSize: 14 }}>{n}</Tag>
                  ))
                ) : (
                  <Text type="secondary">未识别到</Text>
                )}
              </div>
              <div>
                <Text strong>报关单号：</Text>
                {result.customs_numbers.length > 0 ? (
                  result.customs_numbers.map((n, i) => (
                    <Tag color="green" key={i} style={{ fontSize: 14 }}>{n}</Tag>
                  ))
                ) : (
                  <Text type="secondary">未识别到</Text>
                )}
              </div>
            </div>
          )}
        </Card>
      )}
    </div>
  )
}
