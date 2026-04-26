import { useState, useEffect, useCallback } from 'react'
import { useNavigate } from 'react-router-dom'
import { Button, Table, Upload, Popconfirm, message, Space, Tag } from 'antd'
import { UploadOutlined, EditOutlined, DeleteOutlined } from '@ant-design/icons'
import type { UploadProps } from 'antd'
import { listDocuments, uploadDocument, deleteDocument, DocumentInfo } from '../api/client'

export default function HomePage() {
  const [docs, setDocs] = useState<DocumentInfo[]>([])
  const [loading, setLoading] = useState(false)
  const navigate = useNavigate()

  const fetchDocs = useCallback(async () => {
    setLoading(true)
    try {
      const result = await listDocuments()
      setDocs(result)
    } catch {
      message.error('获取文档列表失败')
    } finally {
      setLoading(false)
    }
  }, [])

  useEffect(() => { fetchDocs() }, [fetchDocs])

  const handleUpload: UploadProps['customRequest'] = async (options) => {
    const file = options.file as File
    try {
      await uploadDocument(file)
      message.success('上传成功')
      fetchDocs()
      options.onSuccess?.('ok')
    } catch {
      message.error('上传失败')
      options.onError?.(new Error('上传失败'))
    }
  }

  const handleDelete = async (id: string) => {
    try {
      await deleteDocument(id)
      message.success('已删除')
      fetchDocs()
    } catch {
      message.error('删除失败')
    }
  }

  const typeColors: Record<string, string> = { xlsx: 'green', docx: 'blue', pdf: 'red' }
  const typeNames: Record<string, string> = { xlsx: 'Excel', docx: 'Word', pdf: 'PDF' }

  const columns = [
    { title: '文件名', dataIndex: 'filename', key: 'filename' },
    {
      title: '类型', dataIndex: 'file_type', key: 'file_type',
      render: (t: string) => <Tag color={typeColors[t] || 'default'}>{typeNames[t] || t}</Tag>,
    },
    { title: '上传时间', dataIndex: 'created_at', key: 'created_at' },
    {
      title: '操作', key: 'actions',
      render: (_: unknown, record: DocumentInfo) => (
        <Space>
          <Button
            size="small"
            icon={<EditOutlined />}
            onClick={() => navigate(`/edit/${record.id}`)}
          >
            编辑
          </Button>
          <Popconfirm title="确认删除？" onConfirm={() => handleDelete(record.id)}>
            <Button size="small" danger icon={<DeleteOutlined />}>删除</Button>
          </Popconfirm>
        </Space>
      ),
    },
  ]

  return (
    <div>
      <div style={{ marginBottom: 16 }}>
        <Upload
          customRequest={handleUpload}
          showUploadList={false}
          accept=".xlsx,.docx,.pdf"
        >
          <Button type="primary" icon={<UploadOutlined />}>上传文档</Button>
        </Upload>
        <span style={{ marginLeft: 12, color: '#888' }}>支持 .xlsx / .docx / .pdf</span>
      </div>
      <Table dataSource={docs} columns={columns} rowKey="id" loading={loading} />
    </div>
  )
}
