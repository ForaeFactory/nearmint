-- 20260601000000_init.sql
-- NearMint Supabase Schema Initialization

-- 1. Enable Required Extensions
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS "pg_trgm";

-- 2. Create public.users Table (Linked to auth.users)
CREATE TABLE public.users (
    id uuid PRIMARY KEY REFERENCES auth.users(id) ON DELETE CASCADE,
    email text,
    stripe_connect_id text,
    reputation_score integer DEFAULT 100,
    created_at timestamptz DEFAULT now(),
    updated_at timestamptz DEFAULT now()
);

-- Trigger to sync auth.users with public.users on signup
CREATE OR REPLACE FUNCTION public.handle_new_user()
RETURNS trigger AS $$
BEGIN
    INSERT INTO public.users (id, email)
    VALUES (new.id, new.email);
    RETURN new;
END;
$$ LANGUAGE plpgsql SECURITY DEFINER;

CREATE OR REPLACE TRIGGER on_auth_user_created
    AFTER INSERT ON auth.users
    FOR EACH ROW EXECUTE FUNCTION public.handle_new_user();

-- 3. Create public.master_cards Table (Global Reference Catalog)
CREATE TABLE public.master_cards (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    name text NOT NULL,
    set_name text NOT NULL,
    card_number text,
    rarity text,
    image_url text,
    tcgplayer_id text UNIQUE,
    metadata jsonb DEFAULT '{}'::jsonb,
    created_at timestamptz DEFAULT now()
);

-- Configure Full-Text Search (FTS) vector and indices
ALTER TABLE public.master_cards
ADD COLUMN fts_vector tsvector
GENERATED ALWAYS AS (
    to_tsvector('english', 
        coalesce(name, '') || ' ' || 
        coalesce(set_name, '') || ' ' || 
        coalesce(card_number, '') || ' ' || 
        coalesce(rarity, '')
    )
) STORED;

CREATE INDEX idx_master_cards_fts ON public.master_cards USING gin (fts_vector);
CREATE INDEX idx_master_cards_name_trgm ON public.master_cards USING gin (name gin_trgm_ops);

-- Helper trigger for automatic updated_at timestamps
CREATE OR REPLACE FUNCTION public.update_updated_at_column()
RETURNS trigger AS $$
BEGIN
    new.updated_at = now();
    RETURN new;
END;
$$ LANGUAGE plpgsql;

-- 4. Create public.user_cards Table (Individual owned instances)
CREATE TABLE public.user_cards (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id uuid NOT NULL REFERENCES public.users(id) ON DELETE CASCADE,
    master_card_id uuid NOT NULL REFERENCES public.master_cards(id) ON DELETE CASCADE,
    condition text NOT NULL,
    purchase_price numeric(10,2),
    market_price numeric(10,2),
    image_url text,
    status text NOT NULL DEFAULT 'In Binder',
    created_at timestamptz DEFAULT now(),
    updated_at timestamptz DEFAULT now()
);

CREATE OR REPLACE TRIGGER update_user_cards_updated_at
    BEFORE UPDATE ON public.user_cards
    FOR EACH ROW EXECUTE FUNCTION public.update_updated_at_column();

-- 5. Create public.binder_layouts Table (Spatial Layout Configuration)
CREATE TABLE public.binder_layouts (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id uuid NOT NULL REFERENCES public.users(id) ON DELETE CASCADE,
    user_card_id uuid NOT NULL REFERENCES public.user_cards(id) ON DELETE CASCADE UNIQUE,
    page_number integer NOT NULL,
    row_position integer NOT NULL,
    col_position integer NOT NULL,
    created_at timestamptz DEFAULT now(),
    updated_at timestamptz DEFAULT now(),
    CONSTRAINT check_row_range CHECK (row_position >= 0 AND row_position <= 2),
    CONSTRAINT check_col_range CHECK (col_position >= 0 AND col_position <= 2),
    CONSTRAINT unique_binder_slot UNIQUE (user_id, page_number, row_position, col_position)
);

CREATE OR REPLACE TRIGGER update_binder_layouts_updated_at
    BEFORE UPDATE ON public.binder_layouts
    FOR EACH ROW EXECUTE FUNCTION public.update_updated_at_column();

-- 6. Configure Row-Level Security (RLS)
ALTER TABLE public.users ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.master_cards ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.user_cards ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.binder_layouts ENABLE ROW LEVEL SECURITY;

-- Users policies
CREATE POLICY "Allow public read access to profiles" ON public.users FOR SELECT USING (true);
CREATE POLICY "Allow users to update their own profile" ON public.users FOR UPDATE USING (auth.uid() = id);

-- Master cards policies (Anyone can read, only service role writes)
CREATE POLICY "Allow public read access to master_cards" ON public.master_cards FOR SELECT USING (true);

-- User cards policies
CREATE POLICY "Allow public read access to user_cards" ON public.user_cards FOR SELECT USING (true);
CREATE POLICY "Allow users to insert their own cards" ON public.user_cards FOR INSERT WITH CHECK (auth.uid() = user_id);
CREATE POLICY "Allow users to update their own cards" ON public.user_cards FOR UPDATE USING (auth.uid() = user_id);
CREATE POLICY "Allow users to delete their own cards" ON public.user_cards FOR DELETE USING (auth.uid() = user_id);

-- Binder layouts policies
CREATE POLICY "Allow public read access to binder_layouts" ON public.binder_layouts FOR SELECT USING (true);
CREATE POLICY "Allow users to insert their own binder layouts" ON public.binder_layouts FOR INSERT WITH CHECK (auth.uid() = user_id);
CREATE POLICY "Allow users to update their own binder layouts" ON public.binder_layouts FOR UPDATE USING (auth.uid() = user_id);
CREATE POLICY "Allow users to delete their own binder layouts" ON public.binder_layouts FOR DELETE USING (auth.uid() = user_id);
