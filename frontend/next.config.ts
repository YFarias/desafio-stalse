import path from "path";
import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  turbopack: {
    // root directory
    root: path.join(__dirname),
  },
};

export default nextConfig;
