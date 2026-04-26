import { useState, useEffect } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import { Button, Spin, message, Space } from 'antd'
import { SaveOutlined, ArrowLeftOutlined } from '@ant-design/icons'
import { loadContent, saveContent, DocumentInfo, getDocument } from '../api/client'

export default function EditorPage() {
  const { id } = useParams<{ id: string }>()
  const [doc, setDoc] = useState<DocumentInfo | null>(null)
  const [content, setContent] = useState<any>(null)
  const [loading, setLoading] = useState(true)
  const navigate = useNavigate()

  useEffect(() => {
    if (!id) return
    (async () => {
      try {
        const [docInfo, docContent] = await Promise.all([
          getDocument(id),
          loadContent(id),
        ])
        setDoc(docInfo)
        setContent(docContent)
      } catch {
        message.error('加载文档失败')
      } finally {
        setLoading(false)
      }
    })()
  }, [id])

  const handleSave = async () => {
    if (!id) return
    try {
      await saveContent(id, content)
      message.success('保存成功')
    } catch {
      message.error('保存失败')
    }
  }

  if (loading) return <Spin size="large" style={{ display: 'block', margin: '100px auto' }} />

  const isExcel = content?.file_type === 'xlsx'
  const isWord = content?.file_type === 'docx'

  return (
    <div>
      <div style={{ marginBottom: 16, display: 'flex', justifyContent: 'space-between' }}>
        <Space>
          <Button icon={<ArrowLeftOutlined />} onClick={() => navigate('/')}>返回</Button>
          <h2 style={{ margin: 0 }}>编辑：{doc?.filename}</h2>
        </Space>
        <Button type="primary" icon={<SaveOutlined />} onClick={handleSave}>保存</Button>
      </div>

      {isExcel && (
        <ExcelEditor cells={content.cells || []} onChange={(cells: any) => setContent({ file_type: 'xlsx', cells })} />
      )}
      {isWord && (
        <WordEditor delta={content.delta || { ops: [] }} onChange={(delta: any) => setContent({ file_type: 'docx', delta })} />
      )}
      {!isExcel && !isWord && <p>暂不支持编辑此文件类型</p>}
    </div>
  )
}

function ExcelEditor({ cells, onChange }: { cells: any[][]; onChange: (cells: any[][]) => void }) {
  const handleCellChange = (row: number, col: number, value: string) => {
    const newCells = cells.map((r: any[]) => [...r])
    while (newCells.length <= row) newCells.push([])
    while (newCells[row].length <= col) newCells[row].push(null)
    newCells[row][col] = { v: value, m: value }
    onChange(newCells)
  }

  const maxRows = Math.max(cells.length, 10)
  const maxCols = Math.max(...cells.map((r: any[]) => r?.length || 0), 8)

  return (
    <div style={{ overflow: 'auto' }}>
      <table style={{ borderCollapse: 'collapse' }}>
        <tbody>
          {Array.from({ length: maxRows }, (_, r) => (
            <tr key={r}>
              {Array.from({ length: maxCols }, (_, c) => {
                const cell = cells[r]?.[c]
                return (
                  <td key={c} style={{ border: '1px solid #ddd', padding: 0 }}>
                    <input
                      value={cell?.m ?? cell?.v ?? ''}
                      onChange={(e) => handleCellChange(r, c, e.target.value)}
                      style={{
                        border: 'none', width: 100, padding: '4px 8px',
                        outline: 'none', fontSize: 14,
                      }}
                    />
                  </td>
                )
              })}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}

function WordEditor({ delta, onChange }: { delta: any; onChange: (delta: any) => void }) {
  const ops = delta.ops || [{ insert: '\n' }]
  const textParts: string[] = []
  for (const op of ops) {
    if (op.insert && op.insert !== '\n') {
      textParts.push(op.insert)
    }
  }
  const text = textParts.join('')

  const handleChange = (value: string) => {
    const parts = value.split('\n')
    const newOps: any[] = []
    for (let i = 0; i < parts.length; i++) {
      if (parts[i]) newOps.push({ insert: parts[i] })
      newOps.push({ insert: '\n' })
    }
    onChange({ ops: newOps })
  }

  return (
    <textarea
      value={text}
      onChange={(e) => handleChange(e.target.value)}
      style={{
        width: '100%', minHeight: 500, padding: 16, fontSize: 15,
        border: '1px solid #d9d9d9', borderRadius: 6, resize: 'vertical',
        lineHeight: 1.8,
      }}
      placeholder="在此编辑文档内容..."
    />
  )
}
