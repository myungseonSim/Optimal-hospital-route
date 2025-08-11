export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="ko">
      <head>
        {/* Kakao Maps SDK */}
        <script
          defer
          src={`https://dapi.kakao.com/v2/maps/sdk.js?appkey=${process.env.NEXT_PUBLIC_KAKAO_APP_KEY}&autoload=false`}
        />
      </head>
      <body className="min-h-screen antialiased">{children}</body>
    </html>
  );
}