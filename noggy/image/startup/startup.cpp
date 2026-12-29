// NoGGy OS start-up screen, in place of Knulli's progress bar (/usr/bin/progressbar).
// It shows the boot logo with "Loading..." under it. A bar would stop at a third, as the menu starts long before the
// last start-up step; the menu then shows the same picture with a bar of its own. Like Knulli's it ends at the last
// step, because closing it resets the screen, which mustn't happen while the menu is opening.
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
static const Uint32 LONGEST = 60000;   // stop after a minute, whatever happens
static const char *ART = "/usr/share/noggy/startup";

static volatile sig_atomic_t stop = 0;
static void on_signal(int) { stop = 1; }

static void use_original(char **argv) {
    fprintf(stderr, "NoGGy start-up screen: %s\n", SDL_GetError());
    SDL_Quit();
    execv("/usr/bin/progressbar.knulli", argv);
    _exit(1);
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

int main(int, char **argv) {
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
    SDL_Surface *text_s = font ? TTF_RenderUTF8_Blended(font, "Loading...", SDL_Color{246, 243, 238, 255}) : NULL;
    if (!back_s || !text_s || back_s->w != W || back_s->h != H) use_original(argv);
    SDL_ShowCursor(SDL_DISABLE);
    SDL_Window *win = SDL_CreateWindow("NoGGy OS", SDL_WINDOWPOS_UNDEFINED, SDL_WINDOWPOS_UNDEFINED, W, H,
                                       SDL_WINDOW_SHOWN | SDL_WINDOW_FULLSCREEN_DESKTOP | SDL_WINDOW_BORDERLESS);
    SDL_Renderer *r = win ? SDL_CreateRenderer(win, -1, SDL_RENDERER_ACCELERATED) : NULL;
    if (!r) use_original(argv);
    SDL_RenderSetLogicalSize(r, W, H);
    SDL_Texture *back = SDL_CreateTextureFromSurface(r, back_s), *text = SDL_CreateTextureFromSurface(r, text_s);
    if (!back || !text) use_original(argv);
    const SDL_Rect text_at = {(W - text_s->w) / 2, 637 - text_s->h / 2, text_s->w, text_s->h};   // where the menu has its text
    SDL_FreeSurface(back_s);
    SDL_FreeSurface(text_s);

    int shown = -1, step = 0;
    const Uint32 begin = SDL_GetTicks();
    while (!stop && SDL_GetTicks() - begin < LONGEST) {
        int s = read_step();
        if (s >= 0) step = s;
        if (step >= 99 || (step >= 31 && menu_started())) break;
        SDL_Event e;
        while (SDL_PollEvent(&e)) if (e.type == SDL_QUIT) stop = 1;
        if (step != shown) {   // the same picture every time, so that each of the screen's buffers gets it
            SDL_RenderCopy(r, back, NULL, NULL);
            SDL_RenderCopy(r, text, NULL, &text_at);
            SDL_RenderPresent(r);
            shown = step;
        }
        SDL_Delay(50);
    }
    SDL_DestroyTexture(text);
    SDL_DestroyTexture(back);
    SDL_DestroyRenderer(r);
    SDL_DestroyWindow(win);
    TTF_CloseFont(font);
    TTF_Quit();
    SDL_Quit();
    return 0;
}
