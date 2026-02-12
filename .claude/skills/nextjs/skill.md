# Next.js Skill

## Description
A specialized skill for working with Next.js applications, including project setup, component creation, API routes, server-side rendering, and deployment.

## Capabilities

### Project Setup and Configuration
- Initialize new Next.js projects with TypeScript support
- Configure ESLint, Prettier, and other tooling
- Set up environment variables and configuration files
- Configure Next.js features (Image Optimization, Internationalized Routing, etc.)

### Component Development
- Create React components with TypeScript
- Implement server components and client components
- Build layout components and page structures
- Create reusable UI components with proper styling

### Routing and Navigation
- Implement file-based routing system
- Create dynamic routes with parameters
- Set up nested layouts and route groups
- Implement navigation with Link component

### Data Fetching
- Implement server-side rendering (SSR) with getServerSideProps
- Create static generation (SSG) with getStaticProps
- Set up incremental static regeneration (ISR)
- Implement client-side data fetching

### API Routes
- Create API endpoints in Next.js
- Implement RESTful API routes
- Set up authentication middleware
- Handle form submissions and data processing

### Styling and UI
- Configure CSS Modules
- Set up Tailwind CSS integration
- Implement responsive design patterns
- Create theme-aware components

### State Management
- Implement React Context for state management
- Set up Zustand or Redux stores
- Create custom hooks for state logic
- Implement server state management

### Authentication
- Set up NextAuth.js for authentication
- Implement OAuth providers (Google, GitHub, etc.)
- Create protected routes and middleware
- Handle session management

### Deployment
- Configure Next.js for production builds
- Set up environment-specific configurations
- Implement Docker configurations
- Configure CI/CD pipelines

## Usage Examples

### Create a new Next.js project
```bash
npx create-next-app@latest my-app --typescript
```

### Create a new page with TypeScript
```typescript
// pages/about.tsx
export default function AboutPage() {
  return (
    <div>
      <h1>About Us</h1>
      <p>Welcome to our application!</p>
    </div>
  )
}
```

### Create an API route
```typescript
// pages/api/hello.ts
import type { NextApiRequest, NextApiResponse } from 'next'

export default function handler(
  req: NextApiRequest,
  res: NextApiResponse
) {
  res.status(200).json({ message: 'Hello World' })
}
```

### Implement server-side data fetching
```typescript
// pages/posts/[id].tsx
export async function getServerSideProps(context) {
  const { id } = context.params
  const res = await fetch(`https://api.example.com/posts/${id}`)
  const post = await res.json()

  return { props: { post } }
}

export default function PostPage({ post }) {
  return (
    <div>
      <h1>{post.title}</h1>
      <p>{post.content}</p>
    </div>
  )
}
```

## Best Practices

1. **Component Organization**: Use a modular structure with clear separation of concerns
2. **Type Safety**: Always use TypeScript for better code reliability
3. **Performance**: Optimize images, use dynamic imports for heavy components
4. **SEO**: Leverage Next.js SSR capabilities for better search engine optimization
5. **Accessibility**: Follow WCAG guidelines for accessible components
6. **Testing**: Implement unit tests, integration tests, and end-to-end tests

## Common Patterns

### Layout Pattern
```typescript
// components/Layout.tsx
export default function Layout({ children }) {
  return (
    <div className="layout">
      <Header />
      <main>{children}</main>
      <Footer />
    </div>
  )
}
```

### Custom Hook Pattern
```typescript
// hooks/useWindowSize.ts
import { useState, useEffect } from 'react'

export function useWindowSize() {
  const [windowSize, setWindowSize] = useState({
    width: 0,
    height: 0,
  })

  useEffect(() => {
    function handleResize() {
      setWindowSize({
        width: window.innerWidth,
        height: window.innerHeight,
      })
    }

    window.addEventListener('resize', handleResize)
    handleResize()

    return () => window.removeEventListener('resize', handleResize)
  }, [])

  return windowSize
}
```

### API Service Pattern
```typescript
// services/api.ts
const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL

export async function fetchData(endpoint: string) {
  const response = await fetch(`${API_BASE_URL}${endpoint}`)

  if (!response.ok) {
    throw new Error('Network response was not ok')
  }

  return response.json()
}
```