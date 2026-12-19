import type { MetadataRoute } from "next";
import { identity } from "@/data/portfolio";
export const dynamic = "force-static";
export default function sitemap(): MetadataRoute.Sitemap {
  return [{ url: identity.url, changeFrequency: "monthly", priority: 1 }];
}
