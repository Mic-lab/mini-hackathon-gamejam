#version 330 core

uniform sampler2D canvasTex;
uniform sampler2D perlinNoise;
uniform float transitionTimer;
uniform int transitionState;
uniform float shakeTimer = -1.0;
uniform float caTimer = -1.0;
uniform int curvature = 0;
uniform float screen_width;
uniform float scroll;
in vec2 uvs;
out vec4 f_color;

const float PI = 3.14159265359;
const vec2 gridSize = vec2(64, 64);
const float caCoef = 0.005;
const float shakeCoef = 0.01;
const vec3 bgColor = vec3(74, 119, 201)/255;

vec2 rotateVec(vec2 vec, float theta) {
    return vec.x * vec2(cos(theta), sin(theta))
    + vec.y * vec2(sin(theta), -cos(theta));
}

float linearEase(float x) {
    return -2*abs(x - 0.5) + 1;
}

void main() {
    // Curvature
    vec2 uvs2 = uvs;
    if (curvature == 1) {
        uvs2 = vec2(uvs.x, uvs.y + -0.3*pow(uvs.x-0.5, 2));
    }
    f_color = vec4(texture(canvasTex, uvs2).rgb, 1.0);
    float centerDist = distance(uvs, vec2(0.5, 0.5));

    // Blurry shake
    if (shakeTimer >= 0) {
        float shakeIntensity = (1 - shakeTimer)*centerDist * shakeCoef;
        vec2 shakeSampleVec = vec2(0.0, shakeIntensity);
        vec4 caSample1 = texture(canvasTex, uvs + shakeSampleVec);
        vec4 caSample2 = texture(canvasTex, uvs - rotateVec(shakeSampleVec, 2.0*PI/3.0));
        vec4 caSample3 = texture(canvasTex, uvs - rotateVec(shakeSampleVec, 4.0*PI/3.0));
        vec4 sampleMix = mix( mix(caSample1, caSample2, 0.5), caSample3, 0.5 );
        f_color = mix(f_color, sampleMix, 0.5);
    }

    // // Chromatic abberation
    // if (caTimer >= 0.0) {
    //     float caIntensity = caTimer*centerDist * caCoef;
    //     vec2 sampleVec = vec2(0.0, caIntensity);
    //     float caSample1 = texture(canvasTex, uvs + sampleVec).r;
    //     float caSample2 = texture(canvasTex, uvs - rotateVec(sampleVec, 2.0*PI/3.0)).g;
    //     float caSample3 = texture(canvasTex, uvs - rotateVec(sampleVec, 4.0*PI/3.0)).b;
    //     f_color.r = caSample1;
    //     f_color.g = caSample2;
    //     f_color.b = caSample3;
    // }

    if (length(f_color.rgb - bgColor) < 0.01) {
        f_color *= 0.8;
        vec2 texturePos = (uvs*vec2(320, 180)*vec2(0.5, 1) + 0.4*vec2(scroll, 0)) / 320;
        texturePos.x = mod(texturePos.x, 1);
        texturePos.y = mod(texturePos.y, 1);
        float n = texture(perlinNoise, texturePos).r;
        f_color *= (1+0.5*n);
        f_color.g *= (1+0.2*n);
    }

    /*
    0  No transition
    1  Starting transition
    -1 Ending transition
    */
    if (transitionState != 0) { 
        float tTimer = transitionTimer;
        if (transitionState == 1) {
            tTimer = 1.0 - transitionTimer;
        }
        f_color.r *= clamp(tTimer, 0, 1);
        f_color.g *= clamp(1.5*tTimer, 0, 1);
        f_color.b *= clamp(2*tTimer, 0, 1);
        // f_color *= tTimer;
        // f_color.rb *= tTimer;

    }
}

