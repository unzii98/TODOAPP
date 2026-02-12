import type { Metadata } from "next";
import { Inter } from "next/font/google";
import "@fontsource/inter/400.css";
import "@fontsource/inter/500.css";
import "@fontsource/inter/600.css";
import "@fontsource/inter/700.css";
import "./globals.css";
import { AuthProvider } from "@/contexts/AuthContext";
import { ToastProvider } from "@/components/ui/Toast";
import { useIsHydrated } from "@/hooks/useIsHydrated";
import { Suspense } from "react";

const inter = Inter({ subsets: ["latin"], variable: "--font-inter" });

export const metadata: Metadata = {
  title: "Todo App - Task Management",
  description: "A simple and elegant todo application to manage your tasks",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <body className={`${inter.variable} min-h-screen bg-gray-50`}>
        <AuthProvider>
          <ToastProvider>
            <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
              <header className="mb-12 text-center">
                <h1 className="text-3xl sm:text-4xl font-bold text-gray-900 mb-2">Todo App</h1>
                <p className="text-gray-600">Manage your tasks efficiently</p>
              </header>
              <main>
                {children}
              </main>
              <footer className="mt-16 pt-8 border-t border-gray-200 text-center text-gray-500 text-sm">
                <p>© 2026 Todo App. All rights reserved.</p>
              </footer>
            </div>
          </ToastProvider>
        </AuthProvider>
      </body>
    </html>
  );
}
