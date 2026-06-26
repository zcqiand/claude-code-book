@SpringBootTest
@Testcontainers
class OcrNotificationIT {

    @Container
    static PostgreSQLContainer<?> postgres = new PostgreSQLContainer<>("postgres:16");

    @DynamicPropertySource
    static void register(DynamicPropertyRegistry r) {
        r.add("spring.datasource.url", postgres::getJdbcUrl);
        r.add("spring.datasource.username", postgres::getUsername);
        r.add("spring.datasource.password", postgres::getPassword);
    }

    @MockBean OcrClient ocrClient;                  -- mock OCR
    @MockBean JavaMailSender mailSender;            -- mock SMTP
    @MockBean RestTemplate restTemplate;            -- mock Webhook

    @Autowired ReceiptService receiptService;
    @Autowired ExpenseService expenseService;
    @Autowired UserRepository userRepo;
    @Autowired ReceiptRepository receiptRepo;

    @Test
    void uploadReceipt_thenSubmit_thenNotify() throws Exception {
        // Given
        when(ocrClient.extractReceipt(any(File.class))).thenReturn(
            new OcrResult("北京快捷酒店", new BigDecimal("458.00"),
                          "travel", LocalDate.of(2025, 1, 15), "INV-2025-001", "raw text"));
        when(mailSender.createMimeMessage()).thenReturn(new MimeMessage((Session) null));

        User manager = userRepo.save(User.builder().name("张经理").email("z@e.com")
            .role(UserRole.MANAGER).department("工程部").build());
        User employee = userRepo.save(User.builder().name("李员工").email="l@e.com"
            .role(UserRole.EMPLOYEE).department("工程部").managerId(manager.getId()).build());

        // When: 上传票据
        MockMultipartFile file = new MockMultipartFile("file", "invoice.jpg",
            "image/jpeg", "fake-image-content".getBytes());
        Receipt receipt = receiptService.upload(1L, file);

        // Then: OCR 识别结果 + 文件元数据 + MIME 校验
        assertThat(receipt.getOcrResult()).contains("北京快捷酒店");
        assertThat(receipt.getFileSize()).isEqualTo(16L);
        assertThat(receipt.getMimeType()).isEqualTo("image/jpeg");

        // When: 提交报销单
        expenseService.submit(1L, employee.getId());

        // Then: 通知被调用 (mock 验证)
        verify(mailSender, atLeastOnce()).send(any(MimeMessage.class));
    }

    @Test
    void uploadReceipt_invalidMime_rejected() {
        MockMultipartFile exeFile = new MockMultipartFile("file", "virus.exe",
            "application/x-msdownload", "MZ".getBytes());
        assertThatThrownBy(() -> receiptService.upload(1L, exeFile))
            .isInstanceOf(ValidationException.class)
            .hasMessageContaining("不支持的文件类型");
    }
}