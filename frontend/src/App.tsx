import { Routes, Route, Link } from 'react-router-dom'
import { Layout, Menu } from 'antd'
import {
  FileTextOutlined,
  EditOutlined,
  PictureOutlined,
  SearchOutlined,
} from '@ant-design/icons'
import HomePage from './pages/HomePage'
import EditorPage from './pages/EditorPage'
import ConvertPage from './pages/ConvertPage'
import RecognizePage from './pages/RecognizePage'

const { Header, Content } = Layout

export default function App() {
  return (
    <Layout style={{ minHeight: '100vh' }}>
      <Header style={{ display: 'flex', alignItems: 'center', padding: '0 24px' }}>
        <Link to="/" style={{ color: '#fff', fontSize: 18, fontWeight: 700, marginRight: 48 }}>
          DocPlatform
        </Link>
        <Menu
          theme="dark"
          mode="horizontal"
          selectable={false}
          items={[
            { key: 'home', icon: <FileTextOutlined />, label: <Link to="/">文档管理</Link> },
            { key: 'convert', icon: <PictureOutlined />, label: <Link to="/convert">格式转换</Link> },
            { key: 'recognize', icon: <SearchOutlined />, label: <Link to="/recognize">号码识别</Link> },
          ]}
        />
      </Header>
      <Content style={{ padding: 24, maxWidth: 1400, margin: '0 auto', width: '100%' }}>
        <Routes>
          <Route path="/" element={<HomePage />} />
          <Route path="/edit/:id" element={<EditorPage />} />
          <Route path="/convert" element={<ConvertPage />} />
          <Route path="/recognize" element={<RecognizePage />} />
        </Routes>
      </Content>
    </Layout>
  )
}
