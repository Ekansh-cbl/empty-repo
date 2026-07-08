const CAMERA_STATE = {
  stream: null,
  activeDeviceId: null,
};

async function getAvailableCameras() {
  const devices = await navigator.mediaDevices.enumerateDevices();
  return devices.filter((device) => device.kind === 'videoinput');
}

async function startCamera(deviceId, videoElement) {
  const constraints = {
    video: deviceId ? { deviceId: { exact: deviceId } } : true,
    audio: false,
  };

  stopCamera();
  const stream = await navigator.mediaDevices.getUserMedia(constraints);
  CAMERA_STATE.stream = stream;
  CAMERA_STATE.activeDeviceId = deviceId || null;
  videoElement.srcObject = stream;
  await videoElement.play();
  return stream;
}

function stopCamera() {
  if (!CAMERA_STATE.stream) return;
  for (const track of CAMERA_STATE.stream.getTracks()) {
    track.stop();
  }
  CAMERA_STATE.stream = null;
}

function captureFrame(videoElement, canvasElement) {
  const context = canvasElement.getContext('2d');
  canvasElement.width = videoElement.videoWidth || 1280;
  canvasElement.height = videoElement.videoHeight || 720;
  context.drawImage(videoElement, 0, 0, canvasElement.width, canvasElement.height);
  return canvasElement.toDataURL('image/jpeg', 0.92);
}

async function initializeCameraCapture({
  listSelector,
  videoSelector,
  canvasSelector,
  statusSelector,
  snapshotButtonsSelector,
  fileInputsSelector,
}) {
  const listElement = document.querySelector(listSelector);
  const videoElement = document.querySelector(videoSelector);
  const canvasElement = document.querySelector(canvasSelector);
  const statusElement = document.querySelector(statusSelector);
  const snapshotButtons = Array.from(document.querySelectorAll(snapshotButtonsSelector));
  const fileInputs = Array.from(document.querySelectorAll(fileInputsSelector));

  if (!navigator.mediaDevices?.getUserMedia) {
    if (statusElement) statusElement.textContent = 'Camera access is not supported in this browser.';
    return;
  }

  try {
    const cameras = await getAvailableCameras();
    if (listElement) {
      listElement.innerHTML = cameras.length
        ? cameras.map((camera, index) => `\n          <button type="button" class="camera-option" data-device-id="${camera.deviceId}">${camera.label || `Camera ${index + 1}`}</button>`).join('')
        : '<div class="text-slate-400 text-sm">No cameras detected yet.</div>';
    }

    if (!cameras.length) {
      if (statusElement) statusElement.textContent = 'No cameras available. Check browser permissions or connect a device.';
      return;
    }

    const preferred = cameras[0];
    await startCamera(preferred.deviceId, videoElement);
    if (statusElement) statusElement.textContent = preferred.label || 'Camera ready';

    if (listElement) {
      listElement.querySelectorAll('[data-device-id]').forEach((button) => {
        button.addEventListener('click', async () => {
          const deviceId = button.getAttribute('data-device-id');
          await startCamera(deviceId, videoElement);
          if (statusElement) statusElement.textContent = button.textContent || 'Camera ready';
        });
      });
    }

    snapshotButtons.forEach((button, index) => {
      button.addEventListener('click', () => {
        const dataUrl = captureFrame(videoElement, canvasElement);
        const input = fileInputs[index];
        if (!input) return;
        input.dataset.captured = 'true';
        input.value = '';
        input.setCustomValidity('');
        input.dispatchEvent(new CustomEvent('camera-captured', { detail: { dataUrl } }));
      });
    });
  } catch (error) {
    if (statusElement) statusElement.textContent = 'Unable to start camera: ' + error.message;
  }
}

window.DualCamCamera = {
  initializeCameraCapture,
  stopCamera,
};
