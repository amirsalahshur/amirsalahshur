import Link from "next/link";
export default function NotFound() {
  return <main className="shell not-found"><p className="eyebrow"><span className="accent-square"/> 404</p><h1>Page not found.</h1><p>The page may have moved. Return to the portfolio to explore selected work.</p><Link className="button button-primary" href="/">Back to portfolio</Link></main>;
}
