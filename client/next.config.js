/** @type {import('next').NextConfig} */
const nextConfig = {
  // Fix Turbopack workspace root detection
  experimental: {
    turbo: {
      root: __dirname,
    },
  },
  
  // Enable standalone output for Docker
  output: 'standalone',
  
  // Disable Turbopack for now to avoid permission issues
  webpack: (config, { buildId, dev, isServer, defaultLoaders, webpack }) => {
    return config;
  },
};

module.exports = nextConfig;
