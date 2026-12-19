import type { Metadata } from "next";
import { ThemeProvider } from "next-themes";
import { identity } from "@/data/portfolio";
import "./globals.css";

export const metadata: Metadata = {
  metadataBase: new URL(identity.url.endsWith('/') ? identity.url : identity.url + '/'),
  title: "Amir Salahshur — Software Engineer",
  description: identity.description,
  authors: [{ name: identity.name, url: identity.url }],
  alternates: { canonical: identity.url },
  openGraph: {
    title: "Amir Salahshur — Software Engineer",
    description: identity.description,
    type: "website",
    url: identity.url,
    siteName: identity.name,
    images: [{ url: identity.url + "/og-image.png", width: 1200, height: 630, alt: "Amir Salahshur — Software Engineer" }],
  },
  twitter: { card: "summary_large_image", title: identity.name, description: identity.description, creator: "@salahshur_amir", images: [identity.url + "/og-image.png"] },
  robots: { index: true, follow: true },
  manifest: identity.url + "/site.webmanifest",
  icons: { icon: identity.url + "/icon.png" },
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="en" suppressHydrationWarning>
      <body>
        <ThemeProvider attribute="data-theme" defaultTheme="system" enableSystem disableTransitionOnChange>
          <a className="skip-link" href="#main-content">Skip to content</a>
          {children}
        </ThemeProvider>
      </body>
    </html>
  );
}
