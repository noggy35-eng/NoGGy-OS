// NoGGy OS start-up screen, in place of Knulli's progress bar (/usr/bin/progressbar).
// It shows the boot logo, and under it what is going on. A bar would stop at a third, as the menu starts long before the
// last start-up step; the menu then shows the same picture with a bar of its own. Like Knulli's it ends at the last
// step, because closing it resets the screen, which mustn't happen while the menu is opening.
// progressbar --message <text> shows a text until the console is switched off. S10noggycheck uses it if the menu doesn't open.
// If anything is missing it runs Knulli's own program instead.
#include <SDL2/SDL.h>
#include <SDL2/SDL_ttf.h>
#include <dirent.h>
#include <signal.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

#define W 1280
#define H 720
static const Uint32 LONGEST = 600000;  // stop after 10 minutes, whatever happens. Preparing a big new card can take a while
static const char *ART = "/usr/share/noggy/startup";

static volatile sig_atomic_t stop = 0;
static void on_signal(int) { stop = 1; }

static void use_original(char **argv) {
    fprintf(stderr, "NoGGy start-up screen: %s\n", SDL_GetError());
    SDL_Quit();
    execv("/usr/bin/progressbar.knulli", argv);
    _exit(1);
}

static bool first_line(const char *path, char *line, int size) {
    line[0] = 0;
    FILE *f = fopen(path, "r");
    if (!f) return false;
    if (!fgets(line, size, f)) line[0] = 0;
    fclose(f);
    line[strcspn(line, "\r\n")] = 0;
    return true;
}

static bool same(const char *a, const char *b) {
    char x[256], y[256];
    return first_line(a, x, sizeof x) && first_line(b, y, sizeof y) && !strcmp(x, y);
}

// The value of a setting in the KNULLI drive's settings file.
static void boot_setting(const char *name, char *value, int size) {
    value[0] = 0;
    FILE *f = fopen("/boot/knulli-boot.conf", "r");
    if (!f) return;
    char line[512];
    const size_t n = strlen(name);
    while (fgets(line, sizeof line, f)) {
        const char *p = line + strspn(line, " ");
        if (strncmp(p, name, n) || p[n] != '=') continue;
        snprintf(value, size, "%s", p + n + 1);
        value[strcspn(value, " \r\n")] = 0;
        break;
    }
    fclose(f);
}

// What to say during a step. Steps that take no time keep the text before them.
static void describe(int step, char *text, int size) {
    char v[256];
    if (step == 2) {
        boot_setting("autoresize", v, sizeof v);
        if (!strcmp(v, "true")) snprintf(text, size, "Making room for your games. This only happens once...");
    } else if (step == 11) {
        boot_setting("sharedevice", v, sizeof v);
        snprintf(text, size, !strcmp(v, "ANYEXTERNAL") || !strcmp(v, "DEV") ? "Looking for your USB drive..." : "Opening the SD card...");
    } else if (step == 12 || step == 13) {
        if (!same("/usr/share/knulli/noggy.version", "/userdata/system/noggy/os-version")) {
            first_line("/usr/share/knulli/noggy.version", v, sizeof v);
            snprintf(text, size, "Setting up NoGGy OS %.30s. This only happens once...", v);
        } else if (step == 12) {
            snprintf(text, size, "Getting your games ready...");
        }
    } else if (step > 13) {
        snprintf(text, size, "Opening the menu...");
    }
}

// The number in "/etc/init.d/S31emulationstation", or -1. 100 for QUIT.
static int read_step() {
    char line[256] = "";
    FILE *f = fopen("/tmp/status.txt", "r");
    if (!f) return -1;
    if (!fgets(line, sizeof line, f)) line[0] = 0;
    fclose(f);
    if (!strncmp(line, "QUIT", 4)) return 100;
    const char *name = strrchr(line, '/');
    name = name ? name + 1 : line;
    return name[0] == 'S' && name[1] >= '0' && name[1] <= '9' ? atoi(name + 1) : -1;
}

static bool menu_started() {
    DIR *d = opendir("/proc");
    if (!d) return false;
    bool found = false;
    while (dirent *e = readdir(d)) {
        if (e->d_name[0] < '1' || e->d_name[0] > '9') continue;
        char path[300], name[32] = "";
        snprintf(path, sizeof path, "/proc/%s/comm", e->d_name);
        FILE *f = fopen(path, "r");
        if (!f) continue;
        if (fgets(name, sizeof name, f) && !strncmp(name, "emulationstatio", 15)) found = true;   // names are cut at 15
        fclose(f);
        if (found) break;
    }
    closedir(d);
    return found;
}

int main(int argc, char **argv) {
    const char *message = argc == 3 && !strcmp(argv[1], "--message") ? argv[2] : NULL;
    signal(SIGTERM, on_signal);
    signal(SIGINT, on_signal);
    if (getenv("NOGGY_ART")) ART = getenv("NOGGY_ART");   // for testing
    SDL_SetHint(SDL_HINT_VIDEO_MINIMIZE_ON_FOCUS_LOSS, "0");
    SDL_SetHint(SDL_HINT_RENDER_SCALE_QUALITY, "1");
    if (SDL_Init(SDL_INIT_VIDEO) < 0 || TTF_Init() < 0) use_original(argv);

    char path[300];
    snprintf(path, sizeof path, "%s/startup.bmp", ART);
    SDL_Surface *back_s = SDL_LoadBMP(path);
    TTF_Font *font = TTF_OpenFont("/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf", 18);
    if (!back_s || !font || back_s->w != W || back_s->h != H) use_original(argv);
    SDL_ShowCursor(SDL_DISABLE);
    SDL_Window *win = SDL_CreateWindow("NoGGy OS", SDL_WINDOWPOS_UNDEFINED, SDL_WINDOWPOS_UNDEFINED, W, H,
                                       SDL_WINDOW_SHOWN | SDL_WINDOW_FULLSCREEN_DESKTOP | SDL_WINDOW_BORDERLESS);
    SDL_Renderer *r = win ? SDL_CreateRenderer(win, -1, SDL_RENDERER_ACCELERATED) : NULL;
    if (!r) use_original(argv);
    SDL_RenderSetLogicalSize(r, W, H);
    SDL_Texture *back = SDL_CreateTextureFromSurface(r, back_s);
    if (!back) use_original(argv);
    SDL_FreeSurface(back_s);

    char text[256] = "Loading...", shown[256] = "";
    if (message) snprintf(text, sizeof text, "%s", message);
    int step = 0, seen = -1;
    const Uint32 begin = SDL_GetTicks();
    while (!stop && (message || SDL_GetTicks() - begin < LONGEST)) {
        int s = message ? -1 : read_step();
        if (s >= 0) step = s;
        if (step != seen) describe(seen = step, text, sizeof text);
        // The last text has to be on the screen before this ends, as it stays there until the menu draws.
        const bool last = step >= 99 || (step >= 31 && menu_started());
        SDL_Event e;
        while (SDL_PollEvent(&e)) if (e.type == SDL_QUIT) stop = 1;
        if (strcmp(text, shown)) {
            SDL_Surface *s = TTF_RenderUTF8_Blended(font, text, SDL_Color{246, 243, 238, 255});
            SDL_Texture *t = s ? SDL_CreateTextureFromSurface(r, s) : NULL;
            if (t) {
                const SDL_Rect at = {(W - s->w) / 2, 637 - s->h / 2, s->w, s->h};   // where the menu has its text
                for (int i = 0; i < 3; i++) {   // each of the screen's buffers gets the same picture
                    SDL_RenderCopy(r, back, NULL, NULL);
                    SDL_RenderCopy(r, t, NULL, &at);
                    SDL_RenderPresent(r);
                }
                SDL_DestroyTexture(t);
                if (getenv("NOGGY_ART")) printf("%s\n", text), fflush(stdout);
            }
            SDL_FreeSurface(s);
            snprintf(shown, sizeof shown, "%s", text);
        }
        if (last) break;
        SDL_Delay(50);
    }
    SDL_DestroyTexture(back);
    SDL_DestroyRenderer(r);
    SDL_DestroyWindow(win);
    TTF_CloseFont(font);
    TTF_Quit();
    SDL_Quit();
    return 0;
}
