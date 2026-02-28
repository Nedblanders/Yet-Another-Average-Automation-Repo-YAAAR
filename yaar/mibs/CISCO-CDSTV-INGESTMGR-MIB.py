# SNMP MIB module (CISCO-CDSTV-INGESTMGR-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CDSTV-INGESTMGR-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:09:37 2026
# On host DESKTOP-8D68KPO platform Windows version 11 by user carso
# Using Python version 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)]

if 'mibBuilder' not in globals():
    import sys

    sys.stderr.write(__doc__)
    sys.exit(1)

# Import base ASN.1 objects even if this MIB does not use it

(Integer,
 OctetString,
 ObjectIdentifier) = mibBuilder.importSymbols(
    "ASN1",
    "Integer",
    "OctetString",
    "ObjectIdentifier")

(NamedValues,) = mibBuilder.importSymbols(
    "ASN1-ENUMERATION",
    "NamedValues")
(ConstraintsIntersection,
 ConstraintsUnion,
 SingleValueConstraint,
 ValueRangeConstraint,
 ValueSizeConstraint) = mibBuilder.importSymbols(
    "ASN1-REFINEMENT",
    "ConstraintsIntersection",
    "ConstraintsUnion",
    "SingleValueConstraint",
    "ValueRangeConstraint",
    "ValueSizeConstraint")

# Import SMI symbols from the MIBs this MIB depends on

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(CiscoURLString,
 CiscoURLStringOrEmpty,
 TimeIntervalMin,
 TimeIntervalSec) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoURLString",
    "CiscoURLStringOrEmpty",
    "TimeIntervalMin",
    "TimeIntervalSec")

(InetAddress,
 InetAddressType,
 InetPortNumber) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType",
    "InetPortNumber")

(ModuleCompliance,
 NotificationGroup,
 ObjectGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup",
    "ObjectGroup")

(Bits,
 Counter32,
 Counter64,
 Gauge32,
 Integer32,
 IpAddress,
 ModuleIdentity,
 MibIdentifier,
 NotificationType,
 ObjectIdentity,
 MibScalar,
 MibTable,
 MibTableRow,
 MibTableColumn,
 TimeTicks,
 Unsigned32,
 iso) = mibBuilder.importSymbols(
    "SNMPv2-SMI",
    "Bits",
    "Counter32",
    "Counter64",
    "Gauge32",
    "Integer32",
    "IpAddress",
    "ModuleIdentity",
    "MibIdentifier",
    "NotificationType",
    "ObjectIdentity",
    "MibScalar",
    "MibTable",
    "MibTableRow",
    "MibTableColumn",
    "TimeTicks",
    "Unsigned32",
    "iso")

(DisplayString,
 PhysAddress,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoCdstvIngestmgrMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 739)
)
if mibBuilder.loadTexts:
    ciscoCdstvIngestmgrMIB.setRevisions(
        ("2010-05-27 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoCdstvIngestmgrMIB.setLastUpdated("201005270000Z")
if mibBuilder.loadTexts:
    ciscoCdstvIngestmgrMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoCdstvIngestmgrMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-cds@cisco.com")
if mibBuilder.loadTexts:
    ciscoCdstvIngestmgrMIB.setDescription("This MIB module defines ingest manager configuration objects that faciliate the management of the Cisco Content Delivery System for TV (CDS-TV) product family. CDS-TV is a suite of products and software applications providing ingest, storage, caching, streaming, playout and on-demand delivery of video to television or set-top-box clients. Abbreviations: CCP Cache Control Protocol CDS Content Delivery System CORBA Common Object Request Broker Architecture ISA Interactive Services Architecture ISV Integrated Streamer-Vault FSI File Service Interface FTP File Transfer Protocol MPEG Motion Picture Experts Group MSA Managed Services Architecture RTSP Real-Time Streaming Protocol STB Set-Top Box Common terms: Catcher: Device responsible for receiving content (typically via satellite dishes and antennae) from content providers or from a Headend-In-The-Sky. Content Ingest: Acquisition of content from a source such as a catcher or an FTP server for storing it locally and making it available to streamers as needed. Ingest Manager: CDS module that takes care of provisioned content objects by collecting metadata, sending messages to the appropriate subsystem to ingest the content, and sending messages to expire the content when the expiration period has passed. Device Roles: Vault: Content delivery application responsible for ingesting and storing video content and making it available to streamers and/or caching nodes. Caching Nodes: Content delivery application responsible for caching content from vault (using CCP) and then streaming content out to streamers over HTTP or CCP. Streamer: Content delivery application responsible for streaming video out to STB's. ISV: Content delivery application capable of acting as both a vault and as a streamer in a single device.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoCdstvIngestMgrMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoCdstvIngestMgrMIBNotifs = _CiscoCdstvIngestMgrMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 739, 0)
)
_CiscoCdstvIngestMgrMIBObjects_ObjectIdentity = ObjectIdentity
ciscoCdstvIngestMgrMIBObjects = _CiscoCdstvIngestMgrMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 739, 1)
)
_CdstvIngestMgrGeneralSettings_ObjectIdentity = ObjectIdentity
cdstvIngestMgrGeneralSettings = _CdstvIngestMgrGeneralSettings_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 739, 1, 1)
)
_CdstvIngestMgrHostAddressType_Type = InetAddressType
_CdstvIngestMgrHostAddressType_Object = MibScalar
cdstvIngestMgrHostAddressType = _CdstvIngestMgrHostAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 739, 1, 1, 1),
    _CdstvIngestMgrHostAddressType_Type()
)
cdstvIngestMgrHostAddressType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvIngestMgrHostAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cdstvIngestMgrHostAddressType.setDescription("This object specifies the type of the IP address (specified by cdstvIngestMgrHostAddress) of the Ingest Manager.")
_CdstvIngestMgrHostAddress_Type = InetAddress
_CdstvIngestMgrHostAddress_Object = MibScalar
cdstvIngestMgrHostAddress = _CdstvIngestMgrHostAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 739, 1, 1, 2),
    _CdstvIngestMgrHostAddress_Type()
)
cdstvIngestMgrHostAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvIngestMgrHostAddress.setStatus("current")
if mibBuilder.loadTexts:
    cdstvIngestMgrHostAddress.setDescription("This object specifies the IP address of the Ingest Manager. The type of this address is specified by cdstvIngestMgrHostAddressType.")


class _CdstvIngestMgrPort_Type(InetPortNumber):
    """Custom type cdstvIngestMgrPort based on InetPortNumber"""
    subtypeSpec = InetPortNumber.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CdstvIngestMgrPort_Type.__name__ = "InetPortNumber"
_CdstvIngestMgrPort_Object = MibScalar
cdstvIngestMgrPort = _CdstvIngestMgrPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 739, 1, 1, 3),
    _CdstvIngestMgrPort_Type()
)
cdstvIngestMgrPort.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvIngestMgrPort.setStatus("current")
if mibBuilder.loadTexts:
    cdstvIngestMgrPort.setDescription("This object specifies the port number to use for listening for inbound connections.")


class _CdstvIngestMgrFsiCallbackPort_Type(InetPortNumber):
    """Custom type cdstvIngestMgrFsiCallbackPort based on InetPortNumber"""
    subtypeSpec = InetPortNumber.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CdstvIngestMgrFsiCallbackPort_Type.__name__ = "InetPortNumber"
_CdstvIngestMgrFsiCallbackPort_Object = MibScalar
cdstvIngestMgrFsiCallbackPort = _CdstvIngestMgrFsiCallbackPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 739, 1, 1, 4),
    _CdstvIngestMgrFsiCallbackPort_Type()
)
cdstvIngestMgrFsiCallbackPort.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvIngestMgrFsiCallbackPort.setStatus("current")
if mibBuilder.loadTexts:
    cdstvIngestMgrFsiCallbackPort.setDescription("This object specifies the port number to use for File Services Interface (FSI) callbacks.")
_CdstvIngestMgrAdditionalPackageWindow_Type = Unsigned32
_CdstvIngestMgrAdditionalPackageWindow_Object = MibScalar
cdstvIngestMgrAdditionalPackageWindow = _CdstvIngestMgrAdditionalPackageWindow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 739, 1, 1, 5),
    _CdstvIngestMgrAdditionalPackageWindow_Type()
)
cdstvIngestMgrAdditionalPackageWindow.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvIngestMgrAdditionalPackageWindow.setStatus("current")
if mibBuilder.loadTexts:
    cdstvIngestMgrAdditionalPackageWindow.setUnits("days")
if mibBuilder.loadTexts:
    cdstvIngestMgrAdditionalPackageWindow.setDescription("This object specifies the additional amount of time to wait once the package expiration window has ended before destroying the stored content package. Typically, when the package expiration window ends, the ingested content package is destroyed from the device. The additional package window adds a grace period to the expiration window.")
_CdstvIngestMgrFtpTimeout_Type = TimeIntervalSec
_CdstvIngestMgrFtpTimeout_Object = MibScalar
cdstvIngestMgrFtpTimeout = _CdstvIngestMgrFtpTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 739, 1, 1, 6),
    _CdstvIngestMgrFtpTimeout_Type()
)
cdstvIngestMgrFtpTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvIngestMgrFtpTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cdstvIngestMgrFtpTimeout.setDescription("This object specifies the maximum period the Ingest Manager waits before timing out an FTP session and terminating the process.")
_CdstvIngestMgrUseAssetIdEnable_Type = TruthValue
_CdstvIngestMgrUseAssetIdEnable_Object = MibScalar
cdstvIngestMgrUseAssetIdEnable = _CdstvIngestMgrUseAssetIdEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 739, 1, 1, 7),
    _CdstvIngestMgrUseAssetIdEnable_Type()
)
cdstvIngestMgrUseAssetIdEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvIngestMgrUseAssetIdEnable.setStatus("current")
if mibBuilder.loadTexts:
    cdstvIngestMgrUseAssetIdEnable.setDescription("This object specifies whether to use the Asset ID (a unique ID assigned to each content ingested into the CDS) for the content name. 'true' indicates that Asset ID is used for the content name. 'false' indicates Asset ID is not used for the content name.")
_CdstvIngestMgrManageCorbaServices_Type = TruthValue
_CdstvIngestMgrManageCorbaServices_Object = MibScalar
cdstvIngestMgrManageCorbaServices = _CdstvIngestMgrManageCorbaServices_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 739, 1, 1, 8),
    _CdstvIngestMgrManageCorbaServices_Type()
)
cdstvIngestMgrManageCorbaServices.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvIngestMgrManageCorbaServices.setStatus("current")
if mibBuilder.loadTexts:
    cdstvIngestMgrManageCorbaServices.setDescription("This object specifies whether the CDS manages the CORBA services. 'true' indicates that CDS manages CORBA services. 'false' indicates that CDS does not manage CORBA services.")
_CdstvIngestMgrRequireNotifyService_Type = TruthValue
_CdstvIngestMgrRequireNotifyService_Object = MibScalar
cdstvIngestMgrRequireNotifyService = _CdstvIngestMgrRequireNotifyService_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 739, 1, 1, 9),
    _CdstvIngestMgrRequireNotifyService_Type()
)
cdstvIngestMgrRequireNotifyService.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvIngestMgrRequireNotifyService.setStatus("current")
if mibBuilder.loadTexts:
    cdstvIngestMgrRequireNotifyService.setDescription("This object specifies whether the CDS requires the use of ISA Notify Service. 'true' indicates that CDS requires the use of ISA Notify Service. 'false' indicates that CDS does not require the use of ISA Notify Service.")


class _CdstvIngestMgrDebugLevel_Type(Integer32):
    """Custom type cdstvIngestMgrDebugLevel based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("errors", 1),
          ("all", 2),
          ("off", 3))
    )


_CdstvIngestMgrDebugLevel_Type.__name__ = "Integer32"
_CdstvIngestMgrDebugLevel_Object = MibScalar
cdstvIngestMgrDebugLevel = _CdstvIngestMgrDebugLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 739, 1, 1, 10),
    _CdstvIngestMgrDebugLevel_Type()
)
cdstvIngestMgrDebugLevel.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvIngestMgrDebugLevel.setStatus("current")
if mibBuilder.loadTexts:
    cdstvIngestMgrDebugLevel.setDescription("This object specifies the amount of debugging information logged. errors(1) - Only error messages are logged. all(2) - Errors, warnings and success message are all logged. off(3) - Debugging is disabled.")
_CdstvIngestMgrMetaDataPublish_Type = TruthValue
_CdstvIngestMgrMetaDataPublish_Object = MibScalar
cdstvIngestMgrMetaDataPublish = _CdstvIngestMgrMetaDataPublish_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 739, 1, 1, 11),
    _CdstvIngestMgrMetaDataPublish_Type()
)
cdstvIngestMgrMetaDataPublish.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvIngestMgrMetaDataPublish.setStatus("current")
if mibBuilder.loadTexts:
    cdstvIngestMgrMetaDataPublish.setDescription("This object specifies whether content metadata is published or not. 'true' indicates that content metadata is published. 'false' indicates that content metadata is not published.")
_CdstvIngestMgrMetaPublishUrl_Type = CiscoURLString
_CdstvIngestMgrMetaPublishUrl_Object = MibScalar
cdstvIngestMgrMetaPublishUrl = _CdstvIngestMgrMetaPublishUrl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 739, 1, 1, 12),
    _CdstvIngestMgrMetaPublishUrl_Type()
)
cdstvIngestMgrMetaPublishUrl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvIngestMgrMetaPublishUrl.setStatus("current")
if mibBuilder.loadTexts:
    cdstvIngestMgrMetaPublishUrl.setDescription("This object specifies the URL where the metadata is published, typically the back-office.")
_CdstvIngestMgrMetaPublishBackupUrl_Type = CiscoURLStringOrEmpty
_CdstvIngestMgrMetaPublishBackupUrl_Object = MibScalar
cdstvIngestMgrMetaPublishBackupUrl = _CdstvIngestMgrMetaPublishBackupUrl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 739, 1, 1, 13),
    _CdstvIngestMgrMetaPublishBackupUrl_Type()
)
cdstvIngestMgrMetaPublishBackupUrl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvIngestMgrMetaPublishBackupUrl.setStatus("current")
if mibBuilder.loadTexts:
    cdstvIngestMgrMetaPublishBackupUrl.setDescription("This object specifies the URL of the backup server where the metadata is published. This string is empty if a backup server URL is not configured.")
_CdstvIngestMgrIngestSettings_ObjectIdentity = ObjectIdentity
cdstvIngestMgrIngestSettings = _CdstvIngestMgrIngestSettings_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 739, 1, 2)
)


class _CdstvIngestMgrIngestInterface_Type(Bits):
    """Custom type cdstvIngestMgrIngestInterface based on Bits"""
    namedValues = NamedValues(
        *(("isa", 0),
          ("ciscoSoap", 1),
          ("prodisSoap", 2))
    )

_CdstvIngestMgrIngestInterface_Type.__name__ = "Bits"
_CdstvIngestMgrIngestInterface_Object = MibScalar
cdstvIngestMgrIngestInterface = _CdstvIngestMgrIngestInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 739, 1, 2, 1),
    _CdstvIngestMgrIngestInterface_Type()
)
cdstvIngestMgrIngestInterface.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvIngestMgrIngestInterface.setStatus("current")
if mibBuilder.loadTexts:
    cdstvIngestMgrIngestInterface.setDescription("This object specifies all ingest interfaces (methods) available, i.e. ISA, Cisco SOAP, Prodis SOAP or any combination of the three. isa(0) - ISA. ciscoSoap(1) - Cisco SOAP prodisSoap(2) - Prodis SOAP.")
_CdstvIngestMgrCiscoSoapUrl_Type = CiscoURLStringOrEmpty
_CdstvIngestMgrCiscoSoapUrl_Object = MibScalar
cdstvIngestMgrCiscoSoapUrl = _CdstvIngestMgrCiscoSoapUrl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 739, 1, 2, 2),
    _CdstvIngestMgrCiscoSoapUrl_Type()
)
cdstvIngestMgrCiscoSoapUrl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvIngestMgrCiscoSoapUrl.setStatus("current")
if mibBuilder.loadTexts:
    cdstvIngestMgrCiscoSoapUrl.setDescription("This object specifies the URL (IP address, port, and directory) on the Vault used to receive content using the Cisco SOAP (Simple Object Access Protocol). An example of the Cisco SOAP URL is http://10.22.216.251:8793/CiscoAIM. This string is empty if Cisco SOAP is not used.")
_CdstvIngestMgrProdisSoapUrl_Type = CiscoURLStringOrEmpty
_CdstvIngestMgrProdisSoapUrl_Object = MibScalar
cdstvIngestMgrProdisSoapUrl = _CdstvIngestMgrProdisSoapUrl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 739, 1, 2, 3),
    _CdstvIngestMgrProdisSoapUrl_Type()
)
cdstvIngestMgrProdisSoapUrl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvIngestMgrProdisSoapUrl.setStatus("current")
if mibBuilder.loadTexts:
    cdstvIngestMgrProdisSoapUrl.setDescription("This object specifies the URL (IP address, port, and directory) on the Vault used to receive content using the Prodis SOAP(Simple Object Access Protocol). An example of the Prodis SOAP URL is http://10.22.216.251:8793/ProdisAIM. This string is empty if Prodis SOAP is not used.")
_CdstvIngestMgrBackOfficeSettings_ObjectIdentity = ObjectIdentity
cdstvIngestMgrBackOfficeSettings = _CdstvIngestMgrBackOfficeSettings_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 739, 1, 3)
)


class _CdstvIngestMgrBackOfficeMaxRetries_Type(Unsigned32):
    """Custom type cdstvIngestMgrBackOfficeMaxRetries based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1000),
    )


_CdstvIngestMgrBackOfficeMaxRetries_Type.__name__ = "Unsigned32"
_CdstvIngestMgrBackOfficeMaxRetries_Object = MibScalar
cdstvIngestMgrBackOfficeMaxRetries = _CdstvIngestMgrBackOfficeMaxRetries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 739, 1, 3, 1),
    _CdstvIngestMgrBackOfficeMaxRetries_Type()
)
cdstvIngestMgrBackOfficeMaxRetries.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvIngestMgrBackOfficeMaxRetries.setStatus("current")
if mibBuilder.loadTexts:
    cdstvIngestMgrBackOfficeMaxRetries.setDescription("This object specifies the maximum number of times to retry a failed communication with the back-office.")
_CdstvIngestMgrBackOfficeRetryInterval_Type = TimeIntervalMin
_CdstvIngestMgrBackOfficeRetryInterval_Object = MibScalar
cdstvIngestMgrBackOfficeRetryInterval = _CdstvIngestMgrBackOfficeRetryInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 739, 1, 3, 2),
    _CdstvIngestMgrBackOfficeRetryInterval_Type()
)
cdstvIngestMgrBackOfficeRetryInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvIngestMgrBackOfficeRetryInterval.setStatus("current")
if mibBuilder.loadTexts:
    cdstvIngestMgrBackOfficeRetryInterval.setDescription("This object specifies the amount of time to wait before retrying a failed communication with the back-office.")
_CdstvIngestMgrBackOfficeTimeout_Type = TimeIntervalSec
_CdstvIngestMgrBackOfficeTimeout_Object = MibScalar
cdstvIngestMgrBackOfficeTimeout = _CdstvIngestMgrBackOfficeTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 739, 1, 3, 3),
    _CdstvIngestMgrBackOfficeTimeout_Type()
)
cdstvIngestMgrBackOfficeTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvIngestMgrBackOfficeTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cdstvIngestMgrBackOfficeTimeout.setDescription("This object specifies the amount of time to wait for the back-office to respond to a communication attempt.")
_CdstvIngestMgrBackOfficeTable_Object = MibTable
cdstvIngestMgrBackOfficeTable = _CdstvIngestMgrBackOfficeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 739, 1, 3, 4)
)
if mibBuilder.loadTexts:
    cdstvIngestMgrBackOfficeTable.setStatus("current")
if mibBuilder.loadTexts:
    cdstvIngestMgrBackOfficeTable.setDescription("A table containing the back-office type and URL settings.")
_CdstvIngestMgrBackOfficeEntry_Object = MibTableRow
cdstvIngestMgrBackOfficeEntry = _CdstvIngestMgrBackOfficeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 739, 1, 3, 4, 1)
)
cdstvIngestMgrBackOfficeEntry.setIndexNames(
    (0, "CISCO-CDSTV-INGESTMGR-MIB", "cdstvIngestMgrBackOfficeIndex"),
)
if mibBuilder.loadTexts:
    cdstvIngestMgrBackOfficeEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdstvIngestMgrBackOfficeEntry.setDescription("An entry (conceptual row) in the table of back-office type and URL settings. Rows are added if new back-offices are configured and deleted if back-offices are disabled.")
_CdstvIngestMgrBackOfficeIndex_Type = Unsigned32
_CdstvIngestMgrBackOfficeIndex_Object = MibTableColumn
cdstvIngestMgrBackOfficeIndex = _CdstvIngestMgrBackOfficeIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 739, 1, 3, 4, 1, 1),
    _CdstvIngestMgrBackOfficeIndex_Type()
)
cdstvIngestMgrBackOfficeIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdstvIngestMgrBackOfficeIndex.setStatus("current")
if mibBuilder.loadTexts:
    cdstvIngestMgrBackOfficeIndex.setDescription("This object uniquely identifies a back-office.")


class _CdstvIngestMgrBackOfficeType_Type(Integer32):
    """Custom type cdstvIngestMgrBackOfficeType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("totalManage", 2))
    )


_CdstvIngestMgrBackOfficeType_Type.__name__ = "Integer32"
_CdstvIngestMgrBackOfficeType_Object = MibTableColumn
cdstvIngestMgrBackOfficeType = _CdstvIngestMgrBackOfficeType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 739, 1, 3, 4, 1, 2),
    _CdstvIngestMgrBackOfficeType_Type()
)
cdstvIngestMgrBackOfficeType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvIngestMgrBackOfficeType.setStatus("current")
if mibBuilder.loadTexts:
    cdstvIngestMgrBackOfficeType.setDescription("This object specifies the type of back-office support used. none(1) - No back-office support. totalManage(2) - Use TotalManage back-office support.")
_CdstvIngestMgrBackOfficeUrl_Type = CiscoURLStringOrEmpty
_CdstvIngestMgrBackOfficeUrl_Object = MibTableColumn
cdstvIngestMgrBackOfficeUrl = _CdstvIngestMgrBackOfficeUrl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 739, 1, 3, 4, 1, 3),
    _CdstvIngestMgrBackOfficeUrl_Type()
)
cdstvIngestMgrBackOfficeUrl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvIngestMgrBackOfficeUrl.setStatus("current")
if mibBuilder.loadTexts:
    cdstvIngestMgrBackOfficeUrl.setDescription("This object specifies the location (URL) of the back-office. This string is empty if back-office support is disabled.")
_CdstvIngestMgrContentStoreSettings_ObjectIdentity = ObjectIdentity
cdstvIngestMgrContentStoreSettings = _CdstvIngestMgrContentStoreSettings_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 739, 1, 4)
)


class _CdstvIngestMgrContentStore_Type(Integer32):
    """Custom type cdstvIngestMgrContentStore based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("isa", 2),
          ("fsi", 3),
          ("ngod", 4),
          ("openStream", 5))
    )


_CdstvIngestMgrContentStore_Type.__name__ = "Integer32"
_CdstvIngestMgrContentStore_Object = MibScalar
cdstvIngestMgrContentStore = _CdstvIngestMgrContentStore_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 739, 1, 4, 1),
    _CdstvIngestMgrContentStore_Type()
)
cdstvIngestMgrContentStore.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvIngestMgrContentStore.setStatus("current")
if mibBuilder.loadTexts:
    cdstvIngestMgrContentStore.setDescription("This object specifies the type of content store used. none(1) - Content store is disabled. isa(2) - Use ISA content store. fsi(3) - Use FSI content store. ngod(4) - Use Next-Generation On-Demand (NGOD) content store. openStream(5) - Use OpenStream content store.")
_CdstvIngestMgrContentStoreUrl_Type = CiscoURLStringOrEmpty
_CdstvIngestMgrContentStoreUrl_Object = MibScalar
cdstvIngestMgrContentStoreUrl = _CdstvIngestMgrContentStoreUrl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 739, 1, 4, 2),
    _CdstvIngestMgrContentStoreUrl_Type()
)
cdstvIngestMgrContentStoreUrl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvIngestMgrContentStoreUrl.setStatus("current")
if mibBuilder.loadTexts:
    cdstvIngestMgrContentStoreUrl.setDescription("This object specifies the URL where the content store is located. This string is empty if content store is disabled.")
_CdstvIngestMgrEncryptionSettings_ObjectIdentity = ObjectIdentity
cdstvIngestMgrEncryptionSettings = _CdstvIngestMgrEncryptionSettings_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 739, 1, 5)
)


class _CdstvIngestMgrEncryptionType_Type(Integer32):
    """Custom type cdstvIngestMgrEncryptionType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("verimatrix", 2),
          ("widevine", 3))
    )


_CdstvIngestMgrEncryptionType_Type.__name__ = "Integer32"
_CdstvIngestMgrEncryptionType_Object = MibScalar
cdstvIngestMgrEncryptionType = _CdstvIngestMgrEncryptionType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 739, 1, 5, 1),
    _CdstvIngestMgrEncryptionType_Type()
)
cdstvIngestMgrEncryptionType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvIngestMgrEncryptionType.setStatus("current")
if mibBuilder.loadTexts:
    cdstvIngestMgrEncryptionType.setDescription("This object specifies the type of encryption used. none(1) - Encryption is disabled. verimatrix(2) - Use Verimatrix encryption. widevine(3) - Use Widevine encryption.")
_CdstvIngestMgrEncryptionTargetUrl_Type = CiscoURLStringOrEmpty
_CdstvIngestMgrEncryptionTargetUrl_Object = MibScalar
cdstvIngestMgrEncryptionTargetUrl = _CdstvIngestMgrEncryptionTargetUrl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 739, 1, 5, 2),
    _CdstvIngestMgrEncryptionTargetUrl_Type()
)
cdstvIngestMgrEncryptionTargetUrl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvIngestMgrEncryptionTargetUrl.setStatus("current")
if mibBuilder.loadTexts:
    cdstvIngestMgrEncryptionTargetUrl.setDescription("This object specifies the location on the encryption server used to send MPEG files for encryption, for example, http://192.168.128.54:7898/files/encrypted. This string will be empty if encryption is disabled.")
_CdstvIngestMgrEncryptionRetrievalUrl_Type = CiscoURLStringOrEmpty
_CdstvIngestMgrEncryptionRetrievalUrl_Object = MibScalar
cdstvIngestMgrEncryptionRetrievalUrl = _CdstvIngestMgrEncryptionRetrievalUrl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 739, 1, 5, 3),
    _CdstvIngestMgrEncryptionRetrievalUrl_Type()
)
cdstvIngestMgrEncryptionRetrievalUrl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvIngestMgrEncryptionRetrievalUrl.setStatus("current")
if mibBuilder.loadTexts:
    cdstvIngestMgrEncryptionRetrievalUrl.setDescription("This object specifies the location on the encryption server used to retrieve encrypted MPEG files, for example, ftp://192.168.128.54:7899/files/encrypted. This string will be empty if encryption is disabled.")
_CiscoCdstvIngestMgrMIBConform_ObjectIdentity = ObjectIdentity
ciscoCdstvIngestMgrMIBConform = _CiscoCdstvIngestMgrMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 739, 2)
)
_CiscoCdstvIngestMgrMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoCdstvIngestMgrMIBCompliances = _CiscoCdstvIngestMgrMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 739, 2, 1)
)
_CiscoCdstvIngestMgrMIBGroups_ObjectIdentity = ObjectIdentity
ciscoCdstvIngestMgrMIBGroups = _CiscoCdstvIngestMgrMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 739, 2, 2)
)

# Managed Objects groups

ciscoCdstvIngestMgrMIBMainObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 739, 2, 2, 1)
)
ciscoCdstvIngestMgrMIBMainObjectGroup.setObjects(
      *(("CISCO-CDSTV-INGESTMGR-MIB", "cdstvIngestMgrHostAddress"),
        ("CISCO-CDSTV-INGESTMGR-MIB", "cdstvIngestMgrPort"),
        ("CISCO-CDSTV-INGESTMGR-MIB", "cdstvIngestMgrFsiCallbackPort"),
        ("CISCO-CDSTV-INGESTMGR-MIB", "cdstvIngestMgrAdditionalPackageWindow"),
        ("CISCO-CDSTV-INGESTMGR-MIB", "cdstvIngestMgrFtpTimeout"),
        ("CISCO-CDSTV-INGESTMGR-MIB", "cdstvIngestMgrUseAssetIdEnable"),
        ("CISCO-CDSTV-INGESTMGR-MIB", "cdstvIngestMgrManageCorbaServices"),
        ("CISCO-CDSTV-INGESTMGR-MIB", "cdstvIngestMgrRequireNotifyService"),
        ("CISCO-CDSTV-INGESTMGR-MIB", "cdstvIngestMgrDebugLevel"),
        ("CISCO-CDSTV-INGESTMGR-MIB", "cdstvIngestMgrMetaDataPublish"),
        ("CISCO-CDSTV-INGESTMGR-MIB", "cdstvIngestMgrMetaPublishUrl"),
        ("CISCO-CDSTV-INGESTMGR-MIB", "cdstvIngestMgrMetaPublishBackupUrl"),
        ("CISCO-CDSTV-INGESTMGR-MIB", "cdstvIngestMgrHostAddressType"))
)
if mibBuilder.loadTexts:
    ciscoCdstvIngestMgrMIBMainObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCdstvIngestMgrMIBMainObjectGroup.setDescription("A collection of objects that provide the configuration of CDS-TV ingest manager.")

ciscoCdstvIngestMgrMIBIngestSettingsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 739, 2, 2, 2)
)
ciscoCdstvIngestMgrMIBIngestSettingsGroup.setObjects(
      *(("CISCO-CDSTV-INGESTMGR-MIB", "cdstvIngestMgrIngestInterface"),
        ("CISCO-CDSTV-INGESTMGR-MIB", "cdstvIngestMgrCiscoSoapUrl"),
        ("CISCO-CDSTV-INGESTMGR-MIB", "cdstvIngestMgrProdisSoapUrl"))
)
if mibBuilder.loadTexts:
    ciscoCdstvIngestMgrMIBIngestSettingsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCdstvIngestMgrMIBIngestSettingsGroup.setDescription("A collection of objects that provide the ingest settings of the CDS-TV ingest manager.")

ciscoCdstvIngestMgrMIBBackOfficeSettingsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 739, 2, 2, 3)
)
ciscoCdstvIngestMgrMIBBackOfficeSettingsGroup.setObjects(
      *(("CISCO-CDSTV-INGESTMGR-MIB", "cdstvIngestMgrBackOfficeMaxRetries"),
        ("CISCO-CDSTV-INGESTMGR-MIB", "cdstvIngestMgrBackOfficeRetryInterval"),
        ("CISCO-CDSTV-INGESTMGR-MIB", "cdstvIngestMgrBackOfficeTimeout"),
        ("CISCO-CDSTV-INGESTMGR-MIB", "cdstvIngestMgrBackOfficeType"),
        ("CISCO-CDSTV-INGESTMGR-MIB", "cdstvIngestMgrBackOfficeUrl"))
)
if mibBuilder.loadTexts:
    ciscoCdstvIngestMgrMIBBackOfficeSettingsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCdstvIngestMgrMIBBackOfficeSettingsGroup.setDescription("A collection of objects that provide the back-office settings of the CDS-TV ingest manager.")

ciscoCdstvIngestMgrMIBContentStoreSettingsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 739, 2, 2, 4)
)
ciscoCdstvIngestMgrMIBContentStoreSettingsGroup.setObjects(
      *(("CISCO-CDSTV-INGESTMGR-MIB", "cdstvIngestMgrContentStore"),
        ("CISCO-CDSTV-INGESTMGR-MIB", "cdstvIngestMgrContentStoreUrl"))
)
if mibBuilder.loadTexts:
    ciscoCdstvIngestMgrMIBContentStoreSettingsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCdstvIngestMgrMIBContentStoreSettingsGroup.setDescription("A collection of objects that provide the content store settings of the CDS-TV ingest manager.")

ciscoCdstvIngestMgrMIBEncryptionSettingsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 739, 2, 2, 5)
)
ciscoCdstvIngestMgrMIBEncryptionSettingsGroup.setObjects(
      *(("CISCO-CDSTV-INGESTMGR-MIB", "cdstvIngestMgrEncryptionType"),
        ("CISCO-CDSTV-INGESTMGR-MIB", "cdstvIngestMgrEncryptionTargetUrl"),
        ("CISCO-CDSTV-INGESTMGR-MIB", "cdstvIngestMgrEncryptionRetrievalUrl"))
)
if mibBuilder.loadTexts:
    ciscoCdstvIngestMgrMIBEncryptionSettingsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCdstvIngestMgrMIBEncryptionSettingsGroup.setDescription("A collection of objects that provide the encryption settings of the CDS-TV ingest manager.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoCdstvIngestMgrMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 739, 2, 1, 1)
)
ciscoCdstvIngestMgrMIBCompliance.setObjects(
      *(("CISCO-CDSTV-INGESTMGR-MIB", "ciscoCdstvIngestMgrMIBMainObjectGroup"),
        ("CISCO-CDSTV-INGESTMGR-MIB", "ciscoCdstvIngestMgrMIBIngestSettingsGroup"),
        ("CISCO-CDSTV-INGESTMGR-MIB", "ciscoCdstvIngestMgrMIBBackOfficeSettingsGroup"),
        ("CISCO-CDSTV-INGESTMGR-MIB", "ciscoCdstvIngestMgrMIBContentStoreSettingsGroup"),
        ("CISCO-CDSTV-INGESTMGR-MIB", "ciscoCdstvIngestMgrMIBEncryptionSettingsGroup"))
)
if mibBuilder.loadTexts:
    ciscoCdstvIngestMgrMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCdstvIngestMgrMIBCompliance.setDescription("The compliance statement for the entities which implement the Cisco CDS TV Ingest Manager MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CDSTV-INGESTMGR-MIB",
    **{"ciscoCdstvIngestmgrMIB": ciscoCdstvIngestmgrMIB,
       "ciscoCdstvIngestMgrMIBNotifs": ciscoCdstvIngestMgrMIBNotifs,
       "ciscoCdstvIngestMgrMIBObjects": ciscoCdstvIngestMgrMIBObjects,
       "cdstvIngestMgrGeneralSettings": cdstvIngestMgrGeneralSettings,
       "cdstvIngestMgrHostAddressType": cdstvIngestMgrHostAddressType,
       "cdstvIngestMgrHostAddress": cdstvIngestMgrHostAddress,
       "cdstvIngestMgrPort": cdstvIngestMgrPort,
       "cdstvIngestMgrFsiCallbackPort": cdstvIngestMgrFsiCallbackPort,
       "cdstvIngestMgrAdditionalPackageWindow": cdstvIngestMgrAdditionalPackageWindow,
       "cdstvIngestMgrFtpTimeout": cdstvIngestMgrFtpTimeout,
       "cdstvIngestMgrUseAssetIdEnable": cdstvIngestMgrUseAssetIdEnable,
       "cdstvIngestMgrManageCorbaServices": cdstvIngestMgrManageCorbaServices,
       "cdstvIngestMgrRequireNotifyService": cdstvIngestMgrRequireNotifyService,
       "cdstvIngestMgrDebugLevel": cdstvIngestMgrDebugLevel,
       "cdstvIngestMgrMetaDataPublish": cdstvIngestMgrMetaDataPublish,
       "cdstvIngestMgrMetaPublishUrl": cdstvIngestMgrMetaPublishUrl,
       "cdstvIngestMgrMetaPublishBackupUrl": cdstvIngestMgrMetaPublishBackupUrl,
       "cdstvIngestMgrIngestSettings": cdstvIngestMgrIngestSettings,
       "cdstvIngestMgrIngestInterface": cdstvIngestMgrIngestInterface,
       "cdstvIngestMgrCiscoSoapUrl": cdstvIngestMgrCiscoSoapUrl,
       "cdstvIngestMgrProdisSoapUrl": cdstvIngestMgrProdisSoapUrl,
       "cdstvIngestMgrBackOfficeSettings": cdstvIngestMgrBackOfficeSettings,
       "cdstvIngestMgrBackOfficeMaxRetries": cdstvIngestMgrBackOfficeMaxRetries,
       "cdstvIngestMgrBackOfficeRetryInterval": cdstvIngestMgrBackOfficeRetryInterval,
       "cdstvIngestMgrBackOfficeTimeout": cdstvIngestMgrBackOfficeTimeout,
       "cdstvIngestMgrBackOfficeTable": cdstvIngestMgrBackOfficeTable,
       "cdstvIngestMgrBackOfficeEntry": cdstvIngestMgrBackOfficeEntry,
       "cdstvIngestMgrBackOfficeIndex": cdstvIngestMgrBackOfficeIndex,
       "cdstvIngestMgrBackOfficeType": cdstvIngestMgrBackOfficeType,
       "cdstvIngestMgrBackOfficeUrl": cdstvIngestMgrBackOfficeUrl,
       "cdstvIngestMgrContentStoreSettings": cdstvIngestMgrContentStoreSettings,
       "cdstvIngestMgrContentStore": cdstvIngestMgrContentStore,
       "cdstvIngestMgrContentStoreUrl": cdstvIngestMgrContentStoreUrl,
       "cdstvIngestMgrEncryptionSettings": cdstvIngestMgrEncryptionSettings,
       "cdstvIngestMgrEncryptionType": cdstvIngestMgrEncryptionType,
       "cdstvIngestMgrEncryptionTargetUrl": cdstvIngestMgrEncryptionTargetUrl,
       "cdstvIngestMgrEncryptionRetrievalUrl": cdstvIngestMgrEncryptionRetrievalUrl,
       "ciscoCdstvIngestMgrMIBConform": ciscoCdstvIngestMgrMIBConform,
       "ciscoCdstvIngestMgrMIBCompliances": ciscoCdstvIngestMgrMIBCompliances,
       "ciscoCdstvIngestMgrMIBCompliance": ciscoCdstvIngestMgrMIBCompliance,
       "ciscoCdstvIngestMgrMIBGroups": ciscoCdstvIngestMgrMIBGroups,
       "ciscoCdstvIngestMgrMIBMainObjectGroup": ciscoCdstvIngestMgrMIBMainObjectGroup,
       "ciscoCdstvIngestMgrMIBIngestSettingsGroup": ciscoCdstvIngestMgrMIBIngestSettingsGroup,
       "ciscoCdstvIngestMgrMIBBackOfficeSettingsGroup": ciscoCdstvIngestMgrMIBBackOfficeSettingsGroup,
       "ciscoCdstvIngestMgrMIBContentStoreSettingsGroup": ciscoCdstvIngestMgrMIBContentStoreSettingsGroup,
       "ciscoCdstvIngestMgrMIBEncryptionSettingsGroup": ciscoCdstvIngestMgrMIBEncryptionSettingsGroup}
)
