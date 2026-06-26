@SpringBootTest
@ActiveProfiles("test")
class ReceiptServiceTest {

    @Autowired ReceiptService receiptService;
    @MockBean OcrClient ocrClient;
    @TempDir Path tempDir;

    @Test
    void upload_validImage_succeeds() {
        when(ocrClient.extractReceipt(any(File.class))).thenReturn(
            new OcrResult("北京酒店", new BigDecimal("458.00"),
                          "travel", LocalDate.of(2025, 1, 15), "INV-001", "raw"));

        MockMultipartFile file = new MockMultipartFile("file", "invoice.jpg",
            "image/jpeg", "fake-content".getBytes());
        Receipt saved = receiptService.upload(1L, file);

        assertThat(saved.getMimeType()).isEqualTo("image/jpeg");
        assertThat(saved.getFilePath()).endsWith(".jpg");
        assertThat(saved.getOcrResult()).contains("北京酒店");
    }

    @Test
    void upload_exeFile_rejectedByMimeWhitelist() {
        MockMultipartFile exeFile = new MockMultipartFile("file", "virus.exe",
            "application/x-msdownload", "MZ".getBytes());
        assertThatThrownBy(() -> receiptService.upload(1L, exeFile))
            .isInstanceOf(ValidationException.class);
    }

    @Test
    void upload_oversizeFile_rejectedBySizeLimit() {
        byte[] bigContent = new byte[11 * 1024 * 1024];           -- 11MB 超过 10MB 限制
        MockMultipartFile bigFile = new MockMultipartFile("file", "huge.jpg",
            "image/jpeg", bigContent);
        assertThatThrownBy(() -> receiptService.upload(1L, bigFile))
            .isInstanceOf(ValidationException.class)
            .hasMessageContaining("文件超过 10MB");
    }

    @Test
    void upload_pathTraversal_renamedToUuid() {
        when(ocrClient.extractReceipt(any(File.class))).thenReturn(...);

        MockMultipartFile traversalFile = new MockMultipartFile("file",
            "../../../etc/passwd", "image/jpeg", "fake".getBytes());
        Receipt saved = receiptService.upload(1L, traversalFile);

        assertThat(saved.getFilePath()).doesNotContain("..");
        assertThat(saved.getFilePath()).doesNotContain("/etc/passwd");
    }
}