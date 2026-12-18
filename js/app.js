/* ==========================================================================
   CLIPO editor
   Engine: BRIA RMBG-1.4, a professional segmentation model, executed locally
   through Transformers.js and ONNX Runtime Web. Nothing is uploaded: the model
   is downloaded once, cached by the browser, then run on your own device.
   ========================================================================== */

(function () {
  "use strict";

  var LIB_SOURCES = [
    "https://cdn.jsdelivr.net/npm/@huggingface/transformers@3.5.1",
    "https://esm.sh/@huggingface/transformers@3.5.1",
  ];
  var MODEL_ID = "briaai/RMBG-1.4";
  /* q8 is the quantised build (44 MB), fp32 is full precision (176 MB). */
  var QUALITY = {
    standard: { dtype: "q8", size: "about 44 MB" },
    maximum: { dtype: "fp32", size: "about 176 MB" },
  };
  var MAX_BYTES = 20 * 1024 * 1024;
  var ACCEPTED = ["image/jpeg", "image/png", "image/webp"];
  var LIB_TIMEOUT = 30000;

  /* A test harness can inject a remover: (file) => Promise<Blob>. */
  var engineOverride = typeof window !== "undefined" ? window.CLIPO_ENGINE : null;

  var el = function (id) { return document.getElementById(id); };

  var dom = {
    dropzone: el("dropzone"),
    fileInput: el("fileInput"),
    workspace: el("workspace"),
    imgOriginal: el("imgOriginal"),
    imgCutout: el("imgCutout"),
    cutoutEmpty: el("cutoutEmpty"),
    previewCanvas: el("previewCanvas"),
    resultEmpty: el("resultEmpty"),
    btnRemove: el("btnRemove"),
    btnPng: el("btnPng"),
    btnJpeg: el("btnJpeg"),
    btnReset: el("btnReset"),
    status: el("status"),
    statusText: el("statusText"),
    progressBar: el("progressBar"),
    errorBox: el("errorBox"),
    engineNote: el("engineNote"),
    quality: el("quality"),
    colorPicker: el("colorPicker"),
    bgFile: el("bgFile"),
    bgFileLabel: el("bgFileLabel"),
  };

  /* Only the tool page carries the editor. */
  if (!dom.dropzone) return;

  var gradients = {
    sunrise: ["#FFE24A", "#FF8A00"],
    ink: ["#3B3B45", "#0C0C0D"],
    candy: ["#FF8A3D", "#5B4BE0"],
    mint: ["#6EE7B7", "#3B82F6"],
  };

  var state = {
    file: null,
    originalUrl: null,
    original: null,
    cutoutUrl: null,
    cutout: null,
    background: { type: "transparent", value: null },
    backgroundImage: null,
    busy: false,
  };

  /* ---------- helpers ---------- */

  function showError(title, detail, withRetry) {
    dom.errorBox.innerHTML =
      "<b>" + title + "</b>" +
      (detail || "") +
      (withRetry ? '<button type="button" class="retry" id="btnRetry">Try again</button>' : "");
    dom.errorBox.hidden = false;
    var retry = el("btnRetry");
    if (retry) retry.addEventListener("click", removeBackground);
  }

  function clearError() {
    dom.errorBox.hidden = true;
    dom.errorBox.textContent = "";
  }

  function setStatus(text, percent) {
    dom.status.hidden = false;
    dom.statusText.textContent = text;
    dom.progressBar.style.width = (percent === null ? 100 : percent) + "%";
  }

  function hideStatus() {
    dom.status.hidden = true;
    dom.progressBar.style.width = "0%";
  }

  function humanSize(bytes) {
    if (bytes < 1024) return bytes + " B";
    if (bytes < 1024 * 1024) return Math.round(bytes / 1024) + " KB";
    return (bytes / (1024 * 1024)).toFixed(1) + " MB";
  }

  function loadImage(src) {
    return new Promise(function (resolve, reject) {
      var img = new Image();
      img.onload = function () { resolve(img); };
      img.onerror = function () { reject(new Error("That image could not be decoded.")); };
      img.src = src;
    });
  }

  function edgeColour(img) {
    var size = 32;
    var c = document.createElement("canvas");
    c.width = size;
    c.height = size;
    var x = c.getContext("2d");
    x.drawImage(img, 0, 0, size, size);
    var d = x.getImageData(0, 0, size, size).data;
    var r = 0, g = 0, b = 0, n = 0;
    for (var i = 0; i < d.length; i += 4) {
      var px = (i / 4) % size;
      var py = Math.floor(i / 4 / size);
      if (px < 3 || px >= size - 3 || py < 3 || py >= size - 3) {
        r += d[i]; g += d[i + 1]; b += d[i + 2]; n++;
      }
    }
    if (!n) return "#ffffff";
    return "rgb(" + Math.round(r / n) + "," + Math.round(g / n) + "," + Math.round(b / n) + ")";
  }

  function canvasFromImage(img) {
    var canvas = document.createElement("canvas");
    canvas.width = img.naturalWidth || img.width;
    canvas.height = img.naturalHeight || img.height;
    canvas.getContext("2d").drawImage(img, 0, 0);
    return canvas;
  }

  /* ---------- file intake ---------- */

  function validate(file) {
    if (!file) return "No file was selected.";
    if (ACCEPTED.indexOf(file.type) === -1) return "Please choose a JPEG, PNG or WebP image.";
    if (file.size > MAX_BYTES) return "That file is " + humanSize(file.size) + ". The limit is 20 MB.";
    return null;
  }

  function acceptFile(file) {
    clearError();
    var problem = validate(file);
    if (problem) {
      showError("That file cannot be used.", problem, false);
      return;
    }

    if (state.originalUrl) URL.revokeObjectURL(state.originalUrl);
    if (state.cutoutUrl) URL.revokeObjectURL(state.cutoutUrl);

    state.file = file;
    state.cutout = null;
    state.cutoutUrl = null;
    state.originalUrl = URL.createObjectURL(file);

    loadImage(state.originalUrl).then(function (img) {
      state.original = img;
      dom.imgOriginal.src = state.originalUrl;
      dom.imgCutout.hidden = true;
      dom.imgCutout.removeAttribute("src");
      dom.cutoutEmpty.hidden = false;
      dom.resultEmpty.hidden = false;
      dom.previewCanvas.hidden = true;

      dom.dropzone.hidden = true;
      dom.workspace.hidden = false;

      dom.btnRemove.disabled = false;
      dom.btnPng.disabled = true;
      dom.btnJpeg.disabled = true;
      dom.btnReset.disabled = false;

      setStatus("Ready: " + file.name + " (" + humanSize(file.size) + ")", 0);
      renderComposite();
    }).catch(function (err) {
      showError("That image could not be opened.", err.message, false);
    });
  }

  /* ---------- engine ---------- */

  var libPromise = null;
  var modelCache = {};

  function currentQuality() {
    var value = dom.quality ? dom.quality.value : "standard";
    return QUALITY[value] || QUALITY.standard;
  }

  function importWithTimeout(url) {
    return new Promise(function (resolve, reject) {
      var settled = false;
      var timer = setTimeout(function () {
        if (!settled) {
          settled = true;
          reject(new Error("Timed out loading the AI library"));
        }
      }, LIB_TIMEOUT);

      import(url).then(function (mod) {
        if (settled) return;
        settled = true;
        clearTimeout(timer);
        resolve(mod);
      }).catch(function (err) {
        if (settled) return;
        settled = true;
        clearTimeout(timer);
        reject(err);
      });
    });
  }

  function loadLibrary() {
    if (libPromise) return libPromise;
    libPromise = new Promise(function (resolve, reject) {
      var i = 0;
      function attempt() {
        if (i >= LIB_SOURCES.length) {
          libPromise = null;
          reject(new Error("The AI library could not be loaded from any source"));
          return;
        }
        importWithTimeout(LIB_SOURCES[i++]).then(function (lib) {
          lib.env.allowLocalModels = false;
          lib.env.useBrowserCache = true;
          resolve(lib);
        }).catch(attempt);
      }
      attempt();
    });
    return libPromise;
  }

  function loadModel(lib, dtype, onProgress) {
    if (modelCache[dtype]) return modelCache[dtype];
    var job = (async function () {
      var model = await lib.AutoModel.from_pretrained(MODEL_ID, {
        dtype: dtype,
        progress_callback: onProgress,
      });
      var processor = await lib.AutoProcessor.from_pretrained(MODEL_ID, {
        progress_callback: onProgress,
      });
      return { model: model, processor: processor };
    })();
    job.catch(function () { delete modelCache[dtype]; });
    modelCache[dtype] = job;
    return job;
  }

  function rawFromCanvas(lib, canvas) {
    if (typeof lib.RawImage.fromCanvas === "function") return lib.RawImage.fromCanvas(canvas);
    return lib.RawImage.read(canvas.toDataURL("image/png"));
  }

  async function runModel(file) {
    var lib = await loadLibrary();

    var onProgress = function (p) {
      if (!p) return;
      if (p.status === "progress" && p.file && /\.onnx$/.test(p.file)) {
        var pct = Math.round(p.progress || 0);
        setStatus("Downloading the AI model (" + pct + "%)", Math.max(2, pct));
      } else if (p.status === "done" && p.file && /\.onnx$/.test(p.file)) {
        setStatus("Model downloaded. Starting the cutout", 100);
      }
    };

    var quality = currentQuality();
    setStatus("Preparing the AI engine", 2);
    var bundle = await loadModel(lib, quality.dtype, onProgress);

    setStatus("Reading your image", 100);
    var objectUrl = URL.createObjectURL(file);
    var img;
    try {
      img = await loadImage(objectUrl);
    } finally {
      URL.revokeObjectURL(objectUrl);
    }

    var width = img.naturalWidth;
    var height = img.naturalHeight;

    /* The model resizes its input to a square, so the mask comes back square.
       Resizing that mask to the photo's own size lines the two up exactly, and
       the photo itself is never cropped: the output canvas is full size. */
    var canvas = canvasFromImage(img);
    var input = await rawFromCanvas(lib, canvas);

    setStatus("Cutting out the subject on your device", 100);
    var processed = await bundle.processor(input);
    var result = await bundle.model({ input: processed.pixel_values });
    var tensor = result.output[0].mul(255).to("uint8");
    var mask = await lib.RawImage.fromTensor(tensor).resize(width, height);
    var maskData = mask.data;
    var stride = mask.width;

    var out = document.createElement("canvas");
    out.width = width;
    out.height = height;
    var ctx = out.getContext("2d");
    ctx.drawImage(canvas, 0, 0);
    var pixels = ctx.getImageData(0, 0, width, height);
    for (var y = 0; y < height; y++) {
      var srcRow = y * stride;
      var dstRow = y * width;
      for (var x = 0; x < width; x++) {
        pixels.data[4 * (dstRow + x) + 3] = maskData[srcRow + x];
      }
    }
    ctx.putImageData(pixels, 0, 0);

    return await new Promise(function (resolve, reject) {
      out.toBlob(function (blob) {
        if (blob) resolve(blob);
        else reject(new Error("The cutout could not be encoded"));
      }, "image/png");
    });
  }

  function removeBackground() {
    if (!state.file || state.busy) return;
    clearError();
    state.busy = true;

    var label = dom.btnRemove.innerHTML;
    dom.btnRemove.disabled = true;
    dom.btnRemove.textContent = "Working";
    setStatus("Starting the segmentation engine", 2);

    var job = engineOverride ? Promise.resolve(engineOverride(state.file)) : runModel(state.file);

    job.then(function (blob) {
      if (!blob || !blob.size) throw new Error("The engine returned an empty result");

      if (state.cutoutUrl) URL.revokeObjectURL(state.cutoutUrl);
      state.cutoutUrl = URL.createObjectURL(blob);

      return loadImage(state.cutoutUrl).then(function (img) {
        state.cutout = img;
        dom.imgCutout.src = state.cutoutUrl;
        dom.imgCutout.hidden = false;
        dom.cutoutEmpty.hidden = true;
        dom.previewCanvas.hidden = false;
        dom.resultEmpty.hidden = true;

        dom.btnPng.disabled = false;
        dom.btnJpeg.disabled = false;
        dom.btnRemove.disabled = false;

        dom.engineNote.textContent = "Model cached. Background removal now works without a network connection.";
        setStatus("Done. The background was removed on this device.", 100);
        renderComposite();
      });
    }).catch(function (err) {
      console.error("CLIPO engine error:", err);
      var detail = err && err.message ? String(err.message).slice(0, 140) : "";
      showError(
        "The segmentation engine did not start.",
        "The first run downloads a " + currentQuality().size + " model from huggingface.co. Check your connection, or a content blocker, then try again." +
          (detail ? "<br><small>Details: " + detail + "</small>" : ""),
        true
      );
      setStatus("Stopped. Nothing was uploaded.", 0);
      dom.btnRemove.disabled = false;
    }).then(function () {
      state.busy = false;
      dom.btnRemove.innerHTML = label;
    });
  }

  /* ---------- composition ---------- */

  function drawBackground(ctx, width, height) {
    var bg = state.background;

    if (bg.type === "solid") {
      ctx.fillStyle = bg.value;
      ctx.fillRect(0, 0, width, height);
      return;
    }

    if (bg.type === "gradient") {
      var pair = gradients[bg.value] || gradients.sunrise;
      var grad = ctx.createLinearGradient(0, 0, width, height);
      grad.addColorStop(0, pair[0]);
      grad.addColorStop(1, pair[1]);
      ctx.fillStyle = grad;
      ctx.fillRect(0, 0, width, height);
      return;
    }

    if (bg.type === "image" && state.backgroundImage) {
      var img = state.backgroundImage;
      var scale = Math.max(width / img.naturalWidth, height / img.naturalHeight);
      var w = img.naturalWidth * scale;
      var h = img.naturalHeight * scale;
      ctx.drawImage(img, (width - w) / 2, (height - h) / 2, w, h);
    }
  }

  function drawSubject(ctx, width, height) {
    if (!state.cutout) return;
    var img = state.cutout;
    var scale = Math.min(width / img.naturalWidth, height / img.naturalHeight);
    var w = img.naturalWidth * scale;
    var h = img.naturalHeight * scale;
    ctx.drawImage(img, (width - w) / 2, (height - h) / 2, w, h);
  }

  function renderTo(canvas, width, height) {
    canvas.width = width;
    canvas.height = height;
    var ctx = canvas.getContext("2d");
    ctx.clearRect(0, 0, width, height);
    drawBackground(ctx, width, height);
    drawSubject(ctx, width, height);
    return canvas;
  }

  function renderComposite() {
    if (!state.cutout) return;
    renderTo(dom.previewCanvas, state.cutout.naturalWidth, state.cutout.naturalHeight);
  }

  /* ---------- background controls ---------- */

  function markActive(nodes, active) {
    Array.prototype.forEach.call(nodes, function (node) {
      var on = node === active;
      node.classList.toggle("is-active", on);
      if (node.hasAttribute("role")) node.setAttribute("aria-checked", String(on));
    });
  }

  var swatches = document.querySelectorAll(".sw");
  var gradButtons = document.querySelectorAll(".grad");

  Array.prototype.forEach.call(swatches, function (btn) {
    btn.addEventListener("click", function () {
      var value = btn.getAttribute("data-bg");
      if (value === "transparent") {
        state.background = { type: "transparent", value: null };
      } else {
        state.background = { type: "solid", value: value };
        dom.colorPicker.value = value.toLowerCase();
      }
      markActive(swatches, btn);
      markActive(gradButtons, null);
      renderComposite();
    });
  });

  Array.prototype.forEach.call(gradButtons, function (btn) {
    btn.addEventListener("click", function () {
      state.background = { type: "gradient", value: btn.getAttribute("data-grad") };
      markActive(gradButtons, btn);
      markActive(swatches, null);
      renderComposite();
    });
  });

  dom.colorPicker.addEventListener("input", function () {
    state.background = { type: "solid", value: dom.colorPicker.value };
    markActive(swatches, null);
    markActive(gradButtons, null);
    renderComposite();
  });

  dom.bgFile.addEventListener("change", function (event) {
    var file = event.target.files && event.target.files[0];
    if (!file) return;
    if (ACCEPTED.indexOf(file.type) === -1) {
      showError("That backdrop cannot be used.", "Choose a JPEG, PNG or WebP image.", false);
      return;
    }
    clearError();
    var url = URL.createObjectURL(file);
    loadImage(url).then(function (img) {
      state.backgroundImage = img;
      state.background = { type: "image", value: file.name };
      markActive(swatches, null);
      markActive(gradButtons, null);
      dom.bgFileLabel.textContent = "Change image";
      renderComposite();
    }).catch(function (err) {
      showError("That backdrop could not be opened.", err.message, false);
    });
  });

  /* ---------- export ---------- */

  function exportImage(format) {
    if (!state.cutout) return;
    var img = state.cutout;
    var canvas = document.createElement("canvas");
    renderTo(canvas, img.naturalWidth, img.naturalHeight);

    if (format === "jpeg" && state.background.type === "transparent") {
      var ctx = canvas.getContext("2d");
      ctx.globalCompositeOperation = "destination-over";
      ctx.fillStyle = "#FFFFFF";
      ctx.fillRect(0, 0, canvas.width, canvas.height);
      ctx.globalCompositeOperation = "source-over";
    }

    var mime = format === "jpeg" ? "image/jpeg" : "image/png";
    var ext = format === "jpeg" ? "jpg" : "png";

    canvas.toBlob(function (blob) {
      if (!blob) {
        showError("The export failed.", "This image may be too large for the device's memory.", false);
        return;
      }
      var url = URL.createObjectURL(blob);
      var link = document.createElement("a");
      var base = state.file ? state.file.name.replace(/\.[^.]+$/, "") : "clipo";
      link.href = url;
      link.download = base + "-clipo." + ext;
      document.body.appendChild(link);
      link.click();
      link.remove();
      setTimeout(function () { URL.revokeObjectURL(url); }, 4000);
      setStatus("Exported " + ext.toUpperCase() + " (" + humanSize(blob.size) + ")", 100);
    }, mime, format === "jpeg" ? 0.94 : undefined);
  }

  dom.btnPng.addEventListener("click", function () { exportImage("png"); });
  dom.btnJpeg.addEventListener("click", function () { exportImage("jpeg"); });

  /* ---------- reset ---------- */

  function reset() {
    if (state.originalUrl) URL.revokeObjectURL(state.originalUrl);
    if (state.cutoutUrl) URL.revokeObjectURL(state.cutoutUrl);

    state.file = null;
    state.originalUrl = null;
    state.original = null;
    state.cutoutUrl = null;
    state.cutout = null;
    state.backgroundImage = null;
    state.background = { type: "transparent", value: null };

    dom.fileInput.value = "";
    dom.bgFile.value = "";
    dom.imgOriginal.removeAttribute("src");
    dom.imgCutout.removeAttribute("src");
    dom.imgCutout.hidden = true;
    dom.previewCanvas.hidden = true;
    dom.cutoutEmpty.hidden = false;
    dom.resultEmpty.hidden = false;
    dom.workspace.hidden = true;
    dom.dropzone.hidden = false;

    dom.btnRemove.disabled = true;
    dom.btnPng.disabled = true;
    dom.btnJpeg.disabled = true;
    dom.btnReset.disabled = true;
    dom.bgFileLabel.textContent = "Upload image";

    markActive(swatches, swatches[0]);
    markActive(gradButtons, null);
    clearError();
    hideStatus();
  }

  dom.btnReset.addEventListener("click", reset);

  /* ---------- input wiring ---------- */

  dom.dropzone.addEventListener("click", function () { dom.fileInput.click(); });
  dom.dropzone.addEventListener("keydown", function (event) {
    if (event.key === "Enter" || event.key === " ") {
      event.preventDefault();
      dom.fileInput.click();
    }
  });

  dom.fileInput.addEventListener("change", function (event) {
    var file = event.target.files && event.target.files[0];
    if (file) acceptFile(file);
  });

  ["dragenter", "dragover"].forEach(function (type) {
    dom.dropzone.addEventListener(type, function (event) {
      event.preventDefault();
      dom.dropzone.classList.add("is-dragover");
    });
  });

  ["dragleave", "dragend"].forEach(function (type) {
    dom.dropzone.addEventListener(type, function () {
      dom.dropzone.classList.remove("is-dragover");
    });
  });

  dom.dropzone.addEventListener("drop", function (event) {
    event.preventDefault();
    dom.dropzone.classList.remove("is-dragover");
    var file = event.dataTransfer && event.dataTransfer.files && event.dataTransfer.files[0];
    if (file) acceptFile(file);
  });

  document.addEventListener("paste", function (event) {
    var items = (event.clipboardData && event.clipboardData.items) || [];
    for (var i = 0; i < items.length; i++) {
      if (items[i].kind === "file" && ACCEPTED.indexOf(items[i].type) !== -1) {
        var file = items[i].getAsFile();
        if (file) {
          acceptFile(file);
          event.preventDefault();
        }
        return;
      }
    }
  });

  if (dom.quality) {
    dom.quality.addEventListener("change", function () {
      var quality = currentQuality();
      dom.engineNote.textContent =
        "The BRIA RMBG-1.4 model (" + quality.size + ") downloads once, then stays cached in your browser.";
    });
  }

  dom.btnRemove.addEventListener("click", removeBackground);

  dom.previewCanvas.hidden = true;
})();
