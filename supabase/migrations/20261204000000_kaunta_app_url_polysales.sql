-- The app moved to https://polysales-pos.vercel.app (renamed PolySales; polysales.vercel.app was taken). Notification
-- links are built from platform_settings.app_url, and OneSignal opens them, so they
-- must point at the address OneSignal's Site URL names.
--
-- Only the old default is replaced: an address someone set by hand stays.

alter table public.platform_settings alter column app_url set default 'https://polysales-pos.vercel.app';

update public.platform_settings
   set app_url = 'https://polysales-pos.vercel.app'
 where app_url = 'https://kaunta-book.vercel.app';
