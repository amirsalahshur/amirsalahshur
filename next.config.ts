import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  output: 'export',
  images: {
    unoptimized: true,
  },
  trailingSlash: true,
  // Default GitHub project Pages path; an owned custom domain can be configured at build time.
  basePath: process.env.NODE_ENV === 'development' ? '' : new URL(process.env.NEXT_PUBLIC_SITE_URL || 'https://amirsalahshur.github.io/amirsalahshur').pathname.replace(/\/$/, ''),
  // Disable server-side features for static export
  typescript: {
    ignoreBuildErrors: false,
  },
  eslint: {
    ignoreDuringBuilds: true,
  },
};

export default nextConfig;
