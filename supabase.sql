create table profiles(id uuid primary key references auth.users on delete cascade,name text,phone text,email text,role text not null default 'student',approved boolean not null default false);
create table lessons(id bigint generated always as identity primary key,module int default 1,title text not null,video text not null,note text,created_at timestamptz default now());
create table news(id bigint generated always as identity primary key,title text not null,body text,created_at timestamptz default now());
create table leads(id bigint generated always as identity primary key,name text check(length(name)<80),phone text check(length(phone)<30),score int,created_at timestamptz default now());
create function new_user() returns trigger language plpgsql security definer set search_path=public as $$begin
insert into profiles(id,name,phone,email) values(new.id,new.raw_user_meta_data->>'name',new.raw_user_meta_data->>'phone',new.email);return new;end$$;
create trigger on_new_user after insert on auth.users for each row execute function new_user();
create function is_admin() returns boolean language sql security definer set search_path=public as $$select exists(select 1 from profiles where id=auth.uid() and role='admin')$$;
create function is_member() returns boolean language sql security definer set search_path=public as $$select exists(select 1 from profiles where id=auth.uid() and (approved or role='admin'))$$;
alter table profiles enable row level security;alter table lessons enable row level security;alter table news enable row level security;alter table leads enable row level security;
create policy p1 on profiles for select using(id=auth.uid() or is_admin());
create policy p2 on profiles for update using(is_admin()) with check(is_admin());
create policy l1 on lessons for select using(is_member());
create policy l2 on lessons for all using(is_admin()) with check(is_admin());
create policy n1 on news for select using(is_member());
create policy n2 on news for all using(is_admin()) with check(is_admin());
create policy d1 on leads for insert with check(true);
create policy d2 on leads for select using(is_admin());

-- Ózińiz saytta dizimnen ótkennen KEYIN, tek usı qatardı óz emailińiz benen iske túsiriń:
-- update profiles set role='admin', approved=true where email='SIZDIN_EMAIL';
