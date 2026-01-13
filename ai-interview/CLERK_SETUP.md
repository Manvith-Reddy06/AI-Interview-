# Clerk Authentication Setup

This project has been configured with Clerk authentication for Next.js App Router. Follow these steps to complete the setup:

## 1. Get Your Clerk API Keys

1. Go to [Clerk Dashboard](https://dashboard.clerk.com/)
2. Create a new application or select an existing one
3. Navigate to the [API Keys page](https://dashboard.clerk.com/last-active?path=api-keys)
4. Copy your **Publishable Key** and **Secret Key**

## 2. Configure Environment Variables

1. Copy the example environment file:
   ```bash
   cp .env.local.example .env.local
   ```

2. Edit `.env.local` and replace the placeholder values with your actual Clerk keys:
   ```bash
   NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY=pk_test_your_actual_publishable_key_here
   CLERK_SECRET_KEY=sk_test_your_actual_secret_key_here
   ```

## 3. Start the Development Server

```bash
npm run dev
```

## 4. Test the Authentication

1. Open your browser to `http://localhost:3000`
2. You should see the sign-in and sign-up buttons in the header
3. Click "Sign Up" to create a new account
4. After signing in, you'll see the UserButton in the header and the authenticated content

## What's Been Configured

### ✅ Middleware (`middleware.ts`)
- Uses `clerkMiddleware()` from `@clerk/nextjs/server`
- Properly configured matcher for Next.js App Router

### ✅ Layout (`app/layout.js`)
- Wrapped with `<ClerkProvider>`
- Added authentication components in the header:
  - `<SignInButton>` and `<SignUpButton>` for unauthenticated users
  - `<UserButton>` for authenticated users
  - `<SignedIn>` and `<SignedOut>` for conditional rendering

### ✅ Main Page (`app/page.js`)
- Demonstrates conditional content based on authentication state
- Shows different UI for signed-in vs signed-out users

### ✅ Environment Security
- `.env.local.example` template with placeholder values
- `.gitignore` properly configured to exclude `.env*` files

## Available Clerk Components

The following Clerk components are now available throughout your app:

- `<SignInButton>` - Opens sign-in modal
- `<SignUpButton>` - Opens sign-up modal  
- `<UserButton>` - User profile dropdown
- `<SignedIn>` - Renders content only for authenticated users
- `<SignedOut>` - Renders content only for unauthenticated users

## Next Steps

1. Customize the authentication flow by adding custom sign-in/sign-up pages
2. Add protected routes using Clerk's authentication helpers
3. Implement user profile management
4. Add role-based access control if needed

## Troubleshooting

- **"Invalid API key" errors**: Double-check your environment variables
- **Middleware not working**: Ensure `middleware.ts` is in the root directory
- **Components not rendering**: Verify `<ClerkProvider>` wraps your app in `layout.js`

For more information, visit the [Clerk Next.js Documentation](https://clerk.com/docs/quickstarts/nextjs).
