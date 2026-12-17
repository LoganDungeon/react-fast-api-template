const API_BASE: string = "/backend";

export async function register(email: string, password: string): Promise<void> {
    const res: Response = await fetch(`${API_BASE}/auth/register`, {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        credentials: "include",
        body: JSON.stringify({ email, password })
    });

    if (!res.ok) {
        throw new Error(await res.text());
    }
}

export async function login(email: string, password: string): Promise<void> {
    const res: Response = await fetch(`${API_BASE}/auth/login`, {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        credentials: "include",
        body: JSON.stringify({ email, password })
    });

    if (!res.ok) {
        throw new Error("Login failed!");
    }
}

export async function logout(): Promise<void> {
    const res: Response = await fetch(`${API_BASE}/auth/logout`, {
        method: "POST",
        credentials: "include",
    });

    if (!res.ok) {
        throw new Error("Error while logging out!");
    }
}

type MeResponse = {
    id: number;
    email: string;
}

// export async function getMe(email: string, password: string) {
export async function getMe(): Promise<MeResponse | null> {
    const res: Response = await fetch(`${API_BASE}/auth/me`, {
        method: "GET",
        credentials: "include",
    });

    if (!res.ok) {
        return null;
    }

    const raw: unknown = await res.json();
    
    if (
        typeof raw !== "object" || 
        raw === null
    ) {
        throw new Error("Invalid response from server");
    }

    const obj: {id?: unknown, email?: unknown} = raw as {id?: unknown, email?: unknown};

    if (
        typeof obj.id !== "number" ||
        typeof obj.email !== "string"
    ) {
        throw new Error("Invalid response from server");
    }

    const data: MeResponse = {
        id: obj.id,
        email: obj.email,
    }

    return data;
}