# main.tsx

## 概述

React 应用入口模块，负责挂载根组件到 DOM 并配置全局 Provider。

## 实现功能

- React 18 渲染入口：通过 `createRoot` 挂载到 `#root` 元素
- 严格模式：`React.StrictMode` 开启开发期双重渲染检测
- Ant Design 国际化：`ConfigProvider` 配置中文语言包（zh_CN）
- 路由支持：`BrowserRouter` 包裹根组件，启用客户端路由

## 输入

无——入口文件不接收外部参数。渲染目标为 `public/index.html` 中的 `<div id="root">`。

## 输出

浏览器中渲染完整的 React 应用。

## 依赖

- `react` / `react-dom/client`：React 18 渲染 API
- `react-router-dom.BrowserRouter`：HTML5 History 路由
- `antd.ConfigProvider` / `antd/locale/zh_CN`：Ant Design 中文配置
- `./App`：根组件

## 注意事项

- `createRoot` 是 React 18 的新 API（非 `ReactDOM.render`），支持并发特性
- `StrictMode` 仅在开发环境生效，生产构建不包含
- 全局配置在此文件一次性注入，后续组件无需单独处理国际化
