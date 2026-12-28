import plistlib
import tempfile
import unittest
import zipfile
from pathlib import Path
from prepare_efi import stage, ARCHIVE

class TestStage(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.src = self.root / "EFI"
        for name in ("BOOT/BOOTx64.efi","OC/OpenCore.efi","Microsoft/Boot/bootmgfw.efi","OC/Drivers/OpenRuntime.efi","OC/ACPI/SSDT.aml"):
            path = self.src / name
            path.parent.mkdir(parents=True,exist_ok=True)
            path.write_bytes(b"MZexample")
        cfg = {"ACPI":{"Add":[{"Enabled":True,"Path":"SSDT.aml"}]},"Misc":{"Security":{"Vault":"Optional"},"Tools":[]},
               "UEFI":{"Drivers":[{"Enabled":True,"Path":"OpenRuntime.efi"}]},"Kernel":{"Add":[]},
               "PlatformInfo":{"Automatic":True,"Generic":{"SystemProductName":"MacBookPro16,4","SystemSerialNumber":"EXAMPLE12345","ROM":bytes(range(6))}}}
        self.config = self.src / "OC/config.plist"
        self.config.write_bytes(plistlib.dumps(cfg))

    def test_archive(self):
        original = self.config.read_bytes()
        stage(self.src,self.root)
        self.assertEqual(self.config.read_bytes(),original)
        with zipfile.ZipFile(self.root / ARCHIVE) as z:
            self.assertNotIn("EFI/Microsoft/Boot/bootmgfw.efi", z.namelist())
            self.assertIn("EFI/OC/Drivers/OpenRuntime.efi",z.namelist())
            self.assertNotIn(b"EXAMPLE12345",z.read("EFI/OC/config.plist"))

    def test_duplicate_serial(self):
        (self.src / "OC/ACPI/SSDT.aml").write_bytes(b"EXAMPLE12345")
        with self.assertRaises(ValueError):
            stage(self.src,self.root)

    def test_missing_driver(self):
        (self.src / "OC/Drivers/OpenRuntime.efi").unlink()
        with self.assertRaisesRegex(ValueError, "Missing or external file: OpenRuntime.efi"):
            stage(self.src,self.root)
