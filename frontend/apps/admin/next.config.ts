import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  transpilePackages: ["@treasure-box/agent-events", "@treasure-box/api-client"],
};

export default nextConfig;