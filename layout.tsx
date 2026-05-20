import { ThemeProvider } from "../components/ThemeProvider";

export const metadata = {
  title: "MentoAI",
  description: "A mental wellbeing tracking platform for students and mentors",
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en" suppressHydrationWarning>
      <body>
        <ThemeProvider>{children}</ThemeProvider>
      </body>
    </html>
  );
}
