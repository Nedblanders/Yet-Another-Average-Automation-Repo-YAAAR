# SNMP MIB module (CISCO-CDSTV-ISA-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CDSTV-ISA-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:09:39 2026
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

(TimeIntervalSec,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "TimeIntervalSec")

(InetAddress,
 InetAddressType,
 InetPortNumber) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType",
    "InetPortNumber")

(SnmpAdminString,) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString")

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

ciscoCdstvIsaMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 755)
)
if mibBuilder.loadTexts:
    ciscoCdstvIsaMIB.setRevisions(
        ("2012-03-13 00:00",
         "2010-08-10 00:00")
    )
if mibBuilder.loadTexts:
    ciscoCdstvIsaMIB.setLastUpdated("201203130000Z")
if mibBuilder.loadTexts:
    ciscoCdstvIsaMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoCdstvIsaMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-cds@cisco.com")
if mibBuilder.loadTexts:
    ciscoCdstvIsaMIB.setDescription("This MIB module defines ISA configuration objects that faciliate the management of the Cisco Content Delivery System for TV (CDS-TV) product family. CDS-TV is a suite of products and software applications providing ingest, storage, caching, streaming, playout and on-demand delivery of video to television or set-top-box clients. Abbreviations: ASI Asynchronous Serial Interface CDS Content Delivery System CORBA Common Object Request Broker Architecture ISA Interactive Services Architecture ISV Integrated Streamer-Vault FSI File Service Interface FTP File Transfer Protocol MPEG Motion Picture Experts Group MSA Managed Services Architecture LSCP Lightweight Stream Control Protocol RTI Roome Telecommunications, Inc RTSP Real-Time Streaming Protocol STB Set-Top Box TTV Tampereen Tietoverkko, Finland Common terms: Catcher: Device responsible for receiving content (typically via satellite dishes and antennae) from content providers or from a Headend-In-The-Sky. Content Ingest: Acquisition of content from a source such as a catcher or an FTP server for storing it locally and making it available to streamers as needed. Vault: Content delivery application responsible for ingesting and storing video content and making it available to streamers. Streamer: Content delivery application responsible for streaming video out to STB's. CorbaLoc: Corba Location (CorbaLoc) refers to a string object reference for a CORBA object that looks similar to a URL and provides a human readable and editable way to specify a location where an IOR (Interoperable Object Reference) can be obtained. An example of a corbaloc URL is: 'corbaloc::160.45.110.41:38693/StandardNS/NameServer-POA/_root' ISA: Time Warner Cable's Interactive Services Architecture is a CORBA-based framework specifying interfaces for communication between various applications and servers in a cable video-on-demand ecosystem, including back-office, billing, subscriber management and streaming.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoCdstvIsaMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoCdstvIsaMIBNotifs = _CiscoCdstvIsaMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 0)
)
_CiscoCdstvIsaMIBObjects_ObjectIdentity = ObjectIdentity
ciscoCdstvIsaMIBObjects = _CiscoCdstvIsaMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1)
)
_CdstvISAConfigGeneral_ObjectIdentity = ObjectIdentity
cdstvISAConfigGeneral = _CdstvISAConfigGeneral_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 1)
)
_CdstvISAConfigFileName_Type = SnmpAdminString
_CdstvISAConfigFileName_Object = MibScalar
cdstvISAConfigFileName = _CdstvISAConfigFileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 1, 1),
    _CdstvISAConfigFileName_Type()
)
cdstvISAConfigFileName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigFileName.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigFileName.setDescription("This object specifies the name of the file that stores the ISA configuration settings.")
_CdstvISAConfigWebServicePort_Type = InetPortNumber
_CdstvISAConfigWebServicePort_Object = MibScalar
cdstvISAConfigWebServicePort = _CdstvISAConfigWebServicePort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 1, 2),
    _CdstvISAConfigWebServicePort_Type()
)
cdstvISAConfigWebServicePort.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigWebServicePort.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigWebServicePort.setDescription("This object specifies the port number used by web service processes listening on this server.")
_CdstvISAConfigMSAEnabled_Type = TruthValue
_CdstvISAConfigMSAEnabled_Object = MibScalar
cdstvISAConfigMSAEnabled = _CdstvISAConfigMSAEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 1, 3),
    _CdstvISAConfigMSAEnabled_Type()
)
cdstvISAConfigMSAEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigMSAEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigMSAEnabled.setDescription("This object specifies whether Managed Services Architecture (MSA) is enabled or disabled. 'true' - MSA is enabled. 'false' - MSA is disabled.")
_CdstvISAConfigTmeEnabled_Type = TruthValue
_CdstvISAConfigTmeEnabled_Object = MibScalar
cdstvISAConfigTmeEnabled = _CdstvISAConfigTmeEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 1, 4),
    _CdstvISAConfigTmeEnabled_Type()
)
cdstvISAConfigTmeEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigTmeEnabled.setStatus("deprecated")
if mibBuilder.loadTexts:
    cdstvISAConfigTmeEnabled.setDescription("This object specifies whether Trick Mode Event (TME) enhancements are enabled. 'true' - TME enhancements enabled. 'false' - TME enhancements disabled. cdstvISAConfigTmeEnabled object is superseded by cdstvISAConfigTmeStatus.")
_CdstvISAConfigLoadQueryInterval_Type = TimeIntervalSec
_CdstvISAConfigLoadQueryInterval_Object = MibScalar
cdstvISAConfigLoadQueryInterval = _CdstvISAConfigLoadQueryInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 1, 5),
    _CdstvISAConfigLoadQueryInterval_Type()
)
cdstvISAConfigLoadQueryInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigLoadQueryInterval.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigLoadQueryInterval.setDescription("This object specifies the time interval (in seconds) between ISA process queries to the CDS database and other internal sources that aid in determining the management and distribution of streams and ingests.")
_CdstvISAConfigPlayNumThreads_Type = Unsigned32
_CdstvISAConfigPlayNumThreads_Object = MibScalar
cdstvISAConfigPlayNumThreads = _CdstvISAConfigPlayNumThreads_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 1, 6),
    _CdstvISAConfigPlayNumThreads_Type()
)
cdstvISAConfigPlayNumThreads.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigPlayNumThreads.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigPlayNumThreads.setDescription("This object specifies the Lightweight Stream Control Protocol (LSCP) number of threads.")
_CdstvISAConfigResourceMgrServiceName_Type = SnmpAdminString
_CdstvISAConfigResourceMgrServiceName_Object = MibScalar
cdstvISAConfigResourceMgrServiceName = _CdstvISAConfigResourceMgrServiceName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 1, 7),
    _CdstvISAConfigResourceMgrServiceName_Type()
)
cdstvISAConfigResourceMgrServiceName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigResourceMgrServiceName.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigResourceMgrServiceName.setDescription("This object specifies the name of the CDS Resource Service Manager that monitors orphan sessions.")
_CdstvISAConfigServicePollTime_Type = TimeIntervalSec
_CdstvISAConfigServicePollTime_Object = MibScalar
cdstvISAConfigServicePollTime = _CdstvISAConfigServicePollTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 1, 8),
    _CdstvISAConfigServicePollTime_Type()
)
cdstvISAConfigServicePollTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigServicePollTime.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigServicePollTime.setDescription("This object specifies the time interval (seconds) between polling for orphan sessions.")
_CdstvISAConfigPreEncryptionEnabled_Type = TruthValue
_CdstvISAConfigPreEncryptionEnabled_Object = MibScalar
cdstvISAConfigPreEncryptionEnabled = _CdstvISAConfigPreEncryptionEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 1, 9),
    _CdstvISAConfigPreEncryptionEnabled_Type()
)
cdstvISAConfigPreEncryptionEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigPreEncryptionEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigPreEncryptionEnabled.setDescription("This object specifies whether pre-encryption support is enabled or disabled. 'true' - Pre-encryption support is enabled. 'false' - Pre-encryption support is disabled.")
_CdstvISAConfigSessionGatewayTable_Object = MibTable
cdstvISAConfigSessionGatewayTable = _CdstvISAConfigSessionGatewayTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 1, 10)
)
if mibBuilder.loadTexts:
    cdstvISAConfigSessionGatewayTable.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigSessionGatewayTable.setDescription("This table lists the Session Gateways Identifiers. This table is supported only for server roles 'streamer' and 'ISV', indicated by the object 'cdstvServerRole' in CISCO-CDSTV-SERVER-MIB.")
_CdstvISAConfigSessionGatewayEntry_Object = MibTableRow
cdstvISAConfigSessionGatewayEntry = _CdstvISAConfigSessionGatewayEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 1, 10, 1)
)
cdstvISAConfigSessionGatewayEntry.setIndexNames(
    (0, "CISCO-CDSTV-ISA-MIB", "cdstvISAConfigSessionGatewayIndex"),
)
if mibBuilder.loadTexts:
    cdstvISAConfigSessionGatewayEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigSessionGatewayEntry.setDescription("An entry in the cdstvISAConfigSessionGatewayTable. A new row is created/destroyed in the cdstvISAConfigSessionGatewayTable whenever session gateway ID's are configured/unconfigured.")
_CdstvISAConfigSessionGatewayIndex_Type = Unsigned32
_CdstvISAConfigSessionGatewayIndex_Object = MibTableColumn
cdstvISAConfigSessionGatewayIndex = _CdstvISAConfigSessionGatewayIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 1, 10, 1, 1),
    _CdstvISAConfigSessionGatewayIndex_Type()
)
cdstvISAConfigSessionGatewayIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdstvISAConfigSessionGatewayIndex.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigSessionGatewayIndex.setDescription("An index into the table containing Session Gateway ID's.")
_CdstvISAConfigSessionGatewayID_Type = SnmpAdminString
_CdstvISAConfigSessionGatewayID_Object = MibTableColumn
cdstvISAConfigSessionGatewayID = _CdstvISAConfigSessionGatewayID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 1, 10, 1, 2),
    _CdstvISAConfigSessionGatewayID_Type()
)
cdstvISAConfigSessionGatewayID.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigSessionGatewayID.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigSessionGatewayID.setDescription("This object specifies the Session Gateway ID used by the backoffice Session Gateway service for registering with the Name Service.")


class _CdstvISAConfigTmeStatus_Type(Integer32):
    """Custom type cdstvISAConfigTmeStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("enableForOpenStream", 1),
          ("enableForMystroMDN", 2),
          ("disabled", 3))
    )


_CdstvISAConfigTmeStatus_Type.__name__ = "Integer32"
_CdstvISAConfigTmeStatus_Object = MibScalar
cdstvISAConfigTmeStatus = _CdstvISAConfigTmeStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 1, 11),
    _CdstvISAConfigTmeStatus_Type()
)
cdstvISAConfigTmeStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigTmeStatus.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigTmeStatus.setDescription("This object specifies whether Trick Mode Event (TME) enhancements are Enabled or Disabled. enableForOpenStream(1) - Enable for OpenStream enableForMystroMDN(2) - Enable for MystroMDN disabled(3) - Disabled")
_CdstvISAConfigContentService_ObjectIdentity = ObjectIdentity
cdstvISAConfigContentService = _CdstvISAConfigContentService_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 2)
)
_CdstvISAConfigContentServiceMasterIpType_Type = InetAddressType
_CdstvISAConfigContentServiceMasterIpType_Object = MibScalar
cdstvISAConfigContentServiceMasterIpType = _CdstvISAConfigContentServiceMasterIpType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 2, 1),
    _CdstvISAConfigContentServiceMasterIpType_Type()
)
cdstvISAConfigContentServiceMasterIpType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigContentServiceMasterIpType.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigContentServiceMasterIpType.setDescription("This object specifies the type of the master IP address of the Content Service, which is specified by cdstvISAConfigContentServiceMasterIp.")
_CdstvISAConfigContentServiceMasterIp_Type = InetAddress
_CdstvISAConfigContentServiceMasterIp_Object = MibScalar
cdstvISAConfigContentServiceMasterIp = _CdstvISAConfigContentServiceMasterIp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 2, 2),
    _CdstvISAConfigContentServiceMasterIp_Type()
)
cdstvISAConfigContentServiceMasterIp.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigContentServiceMasterIp.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigContentServiceMasterIp.setDescription("This object specifies the master IP address of the Content Service, which is the same for all Vault servers in an array. The type of the IP address is specified by cdstvISAConfigContentServiceMasterIpType.")
_CdstvISAConfigContentServiceMasterPort_Type = InetPortNumber
_CdstvISAConfigContentServiceMasterPort_Object = MibScalar
cdstvISAConfigContentServiceMasterPort = _CdstvISAConfigContentServiceMasterPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 2, 3),
    _CdstvISAConfigContentServiceMasterPort_Type()
)
cdstvISAConfigContentServiceMasterPort.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigContentServiceMasterPort.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigContentServiceMasterPort.setDescription("This object specifies the port used by the master Content Service for controlling content.")
_CdstvISAConfigStreamService_ObjectIdentity = ObjectIdentity
cdstvISAConfigStreamService = _CdstvISAConfigStreamService_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 3)
)
_CdstvISAConfigStreamServiceMasterIpType_Type = InetAddressType
_CdstvISAConfigStreamServiceMasterIpType_Object = MibScalar
cdstvISAConfigStreamServiceMasterIpType = _CdstvISAConfigStreamServiceMasterIpType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 3, 1),
    _CdstvISAConfigStreamServiceMasterIpType_Type()
)
cdstvISAConfigStreamServiceMasterIpType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigStreamServiceMasterIpType.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigStreamServiceMasterIpType.setDescription("This object specifies the type of the configured IP address for the Stream Service Master, specified by cdstvISAConfigStreamServiceMasterIp.")
_CdstvISAConfigStreamServiceMasterIp_Type = InetAddress
_CdstvISAConfigStreamServiceMasterIp_Object = MibScalar
cdstvISAConfigStreamServiceMasterIp = _CdstvISAConfigStreamServiceMasterIp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 3, 2),
    _CdstvISAConfigStreamServiceMasterIp_Type()
)
cdstvISAConfigStreamServiceMasterIp.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigStreamServiceMasterIp.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigStreamServiceMasterIp.setDescription("This object specifies the configured IP address for the Stream Service Master. The type of the IP address is specified by cdstvISAConfigStreamServiceMasterIpType.")
_CdstvISAConfigStreamServiceMasterPort_Type = InetPortNumber
_CdstvISAConfigStreamServiceMasterPort_Object = MibScalar
cdstvISAConfigStreamServiceMasterPort = _CdstvISAConfigStreamServiceMasterPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 3, 3),
    _CdstvISAConfigStreamServiceMasterPort_Type()
)
cdstvISAConfigStreamServiceMasterPort.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigStreamServiceMasterPort.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigStreamServiceMasterPort.setDescription("This object specifies the port used by the Stream Service Master for controlling streams.")
_CdstvISAConfigStreamServiceId_Type = SnmpAdminString
_CdstvISAConfigStreamServiceId_Object = MibScalar
cdstvISAConfigStreamServiceId = _CdstvISAConfigStreamServiceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 3, 4),
    _CdstvISAConfigStreamServiceId_Type()
)
cdstvISAConfigStreamServiceId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigStreamServiceId.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigStreamServiceId.setDescription("This object specifies the name of the Stream Service object that is registered with the OpenStream system.")
_CdstvISAConfigStreamServiceKind_Type = SnmpAdminString
_CdstvISAConfigStreamServiceKind_Object = MibScalar
cdstvISAConfigStreamServiceKind = _CdstvISAConfigStreamServiceKind_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 3, 5),
    _CdstvISAConfigStreamServiceKind_Type()
)
cdstvISAConfigStreamServiceKind.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigStreamServiceKind.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigStreamServiceKind.setDescription("This object specifies the Service ID extension.")
_CdstvISAConfigMasterNumThreads_Type = Unsigned32
_CdstvISAConfigMasterNumThreads_Object = MibScalar
cdstvISAConfigMasterNumThreads = _CdstvISAConfigMasterNumThreads_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 3, 6),
    _CdstvISAConfigMasterNumThreads_Type()
)
cdstvISAConfigMasterNumThreads.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigMasterNumThreads.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigMasterNumThreads.setDescription("This object specifies the stream service master number of threads.")


class _CdstvISAConfigStreamSourceIPConfig_Type(Integer32):
    """Custom type cdstvISAConfigStreamSourceIPConfig based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("controlIp", 2),
          ("defaultStreamSourceIp", 3),
          ("streamInterfaceIp", 4))
    )


_CdstvISAConfigStreamSourceIPConfig_Type.__name__ = "Integer32"
_CdstvISAConfigStreamSourceIPConfig_Object = MibScalar
cdstvISAConfigStreamSourceIPConfig = _CdstvISAConfigStreamSourceIPConfig_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 3, 7),
    _CdstvISAConfigStreamSourceIPConfig_Type()
)
cdstvISAConfigStreamSourceIPConfig.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigStreamSourceIPConfig.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigStreamSourceIPConfig.setDescription("This object specifies the type of the source IP address that is included in the session setup header. Possible values are: none(1) - No IP address included in session setup header controlIp(2) - Control IP. defaultStreamSourceIp(3) - Default Stream Source IP. streamInterfaceIp(4) - Stream Interface IP.")
_CdstvISAConfigStreamSourcePort_Type = InetPortNumber
_CdstvISAConfigStreamSourcePort_Object = MibScalar
cdstvISAConfigStreamSourcePort = _CdstvISAConfigStreamSourcePort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 3, 8),
    _CdstvISAConfigStreamSourcePort_Type()
)
cdstvISAConfigStreamSourcePort.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigStreamSourcePort.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigStreamSourcePort.setDescription("This object specifies the Streamer port used for streaming.")


class _CdstvISAConfigStreamingMode_Type(Integer32):
    """Custom type cdstvISAConfigStreamingMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("asi", 1),
          ("gige", 2))
    )


_CdstvISAConfigStreamingMode_Type.__name__ = "Integer32"
_CdstvISAConfigStreamingMode_Object = MibScalar
cdstvISAConfigStreamingMode = _CdstvISAConfigStreamingMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 3, 9),
    _CdstvISAConfigStreamingMode_Type()
)
cdstvISAConfigStreamingMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigStreamingMode.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigStreamingMode.setDescription("This object specifies the mode expected by the next device in the network. Possible options are: asi(1) - ASI mode. gige(2) - GigE mode.")
_CdstvISAConfigStreamHeadendIdType_Type = InetAddressType
_CdstvISAConfigStreamHeadendIdType_Object = MibScalar
cdstvISAConfigStreamHeadendIdType = _CdstvISAConfigStreamHeadendIdType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 3, 10),
    _CdstvISAConfigStreamHeadendIdType_Type()
)
cdstvISAConfigStreamHeadendIdType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigStreamHeadendIdType.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigStreamHeadendIdType.setDescription("This object specifies the type of the Headend ID for the Streaming Service, specified by cdstvISAConfigStreamHeadendId.")
_CdstvISAConfigStreamHeadendId_Type = InetAddress
_CdstvISAConfigStreamHeadendId_Object = MibScalar
cdstvISAConfigStreamHeadendId = _CdstvISAConfigStreamHeadendId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 3, 11),
    _CdstvISAConfigStreamHeadendId_Type()
)
cdstvISAConfigStreamHeadendId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigStreamHeadendId.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigStreamHeadendId.setDescription("This object specifies the Headend ID for the Streaming Service. The address type of the Headend ID is specified by cdstvISAConfigStreamHeadendIdType.")
_CdstvISAConfigStreamTimeout_Type = TimeIntervalSec
_CdstvISAConfigStreamTimeout_Object = MibScalar
cdstvISAConfigStreamTimeout = _CdstvISAConfigStreamTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 3, 12),
    _CdstvISAConfigStreamTimeout_Type()
)
cdstvISAConfigStreamTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigStreamTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigStreamTimeout.setDescription("This object specifies the maximum time allowed (seconds) before a stream object is played.")
_CdstvISAConfigNamingService_ObjectIdentity = ObjectIdentity
cdstvISAConfigNamingService = _CdstvISAConfigNamingService_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 4)
)
_CdstvISAConfigNamingServiceIpType_Type = InetAddressType
_CdstvISAConfigNamingServiceIpType_Object = MibScalar
cdstvISAConfigNamingServiceIpType = _CdstvISAConfigNamingServiceIpType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 4, 1),
    _CdstvISAConfigNamingServiceIpType_Type()
)
cdstvISAConfigNamingServiceIpType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigNamingServiceIpType.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigNamingServiceIpType.setDescription("This object specifies the type of the IP address of the CORBA Naming Service used by the OpenStream system. The IP address is specified by cdstvISAConfigNamingServiceIp.")
_CdstvISAConfigNamingServiceIp_Type = InetAddress
_CdstvISAConfigNamingServiceIp_Object = MibScalar
cdstvISAConfigNamingServiceIp = _CdstvISAConfigNamingServiceIp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 4, 2),
    _CdstvISAConfigNamingServiceIp_Type()
)
cdstvISAConfigNamingServiceIp.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigNamingServiceIp.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigNamingServiceIp.setDescription("This object specifies the IP address of the CORBA Naming Service used by the OpenStream system. The type of the address is specified by cdstvISAConfigNamingServiceIpType.")
_CdstvISAConfigNamingServicePort_Type = InetPortNumber
_CdstvISAConfigNamingServicePort_Object = MibScalar
cdstvISAConfigNamingServicePort = _CdstvISAConfigNamingServicePort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 4, 3),
    _CdstvISAConfigNamingServicePort_Type()
)
cdstvISAConfigNamingServicePort.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigNamingServicePort.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigNamingServicePort.setDescription("This object specifies the port of the Naming Service used by the OpenStream system.")
_CdstvISAConfigNotifyService_ObjectIdentity = ObjectIdentity
cdstvISAConfigNotifyService = _CdstvISAConfigNotifyService_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 5)
)
_CdstvISAConfigNotifyServiceIpType_Type = InetAddressType
_CdstvISAConfigNotifyServiceIpType_Object = MibScalar
cdstvISAConfigNotifyServiceIpType = _CdstvISAConfigNotifyServiceIpType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 5, 1),
    _CdstvISAConfigNotifyServiceIpType_Type()
)
cdstvISAConfigNotifyServiceIpType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigNotifyServiceIpType.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigNotifyServiceIpType.setDescription("This object specifies the type of the IP address of the CORBA Notification Service used by the OpenStream system. The IP address is specified by cdstvISAConfigNotifyServiceIp.")
_CdstvISAConfigNotifyServiceIp_Type = InetAddress
_CdstvISAConfigNotifyServiceIp_Object = MibScalar
cdstvISAConfigNotifyServiceIp = _CdstvISAConfigNotifyServiceIp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 5, 2),
    _CdstvISAConfigNotifyServiceIp_Type()
)
cdstvISAConfigNotifyServiceIp.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigNotifyServiceIp.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigNotifyServiceIp.setDescription("This object specifies the IP address of the CORBA Notification Service used by the OpenStream system. The type of this address is specified by cdstvISAConfigNotifyServiceIpType.")
_CdstvISAConfigNotifyServicePort_Type = InetPortNumber
_CdstvISAConfigNotifyServicePort_Object = MibScalar
cdstvISAConfigNotifyServicePort = _CdstvISAConfigNotifyServicePort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 5, 3),
    _CdstvISAConfigNotifyServicePort_Type()
)
cdstvISAConfigNotifyServicePort.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigNotifyServicePort.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigNotifyServicePort.setDescription("The port of the Notification Service used by the OpenStream system.")
_CdstvISAConfigNotifyServiceFactory_Type = SnmpAdminString
_CdstvISAConfigNotifyServiceFactory_Object = MibScalar
cdstvISAConfigNotifyServiceFactory = _CdstvISAConfigNotifyServiceFactory_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 5, 4),
    _CdstvISAConfigNotifyServiceFactory_Type()
)
cdstvISAConfigNotifyServiceFactory.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigNotifyServiceFactory.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigNotifyServiceFactory.setDescription("This object specifies the name used to locate the Notify Service through the 'corbaloc' protocol.")
_CdstvISAConfigContentStore_ObjectIdentity = ObjectIdentity
cdstvISAConfigContentStore = _CdstvISAConfigContentStore_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 6)
)
_CdstvISAConfigContentStoreName_Type = SnmpAdminString
_CdstvISAConfigContentStoreName_Object = MibScalar
cdstvISAConfigContentStoreName = _CdstvISAConfigContentStoreName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 6, 1),
    _CdstvISAConfigContentStoreName_Type()
)
cdstvISAConfigContentStoreName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigContentStoreName.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigContentStoreName.setDescription("This object specifies the name of the CDS Content Store object that is registered with the OpenStream system.")
_CdstvISAConfigContentStoreKind_Type = SnmpAdminString
_CdstvISAConfigContentStoreKind_Object = MibScalar
cdstvISAConfigContentStoreKind = _CdstvISAConfigContentStoreKind_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 6, 2),
    _CdstvISAConfigContentStoreKind_Type()
)
cdstvISAConfigContentStoreKind.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigContentStoreKind.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigContentStoreKind.setDescription("This object specifies the content store ID extension.")
_CdstvISAConfigContentNumThreads_Type = Unsigned32
_CdstvISAConfigContentNumThreads_Object = MibScalar
cdstvISAConfigContentNumThreads = _CdstvISAConfigContentNumThreads_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 6, 3),
    _CdstvISAConfigContentNumThreads_Type()
)
cdstvISAConfigContentNumThreads.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigContentNumThreads.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigContentNumThreads.setDescription("This object specifies the content store number of threads.")
_CdstvISAConfigFactory_ObjectIdentity = ObjectIdentity
cdstvISAConfigFactory = _CdstvISAConfigFactory_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 7)
)
_CdstvISAConfigFactoryId_Type = SnmpAdminString
_CdstvISAConfigFactoryId_Object = MibScalar
cdstvISAConfigFactoryId = _CdstvISAConfigFactoryId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 7, 1),
    _CdstvISAConfigFactoryId_Type()
)
cdstvISAConfigFactoryId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigFactoryId.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigFactoryId.setDescription("This object specifies a name that identifies the root directory of the ISA factories where all factories need to register.")
_CdstvISAConfigFactoryKind_Type = SnmpAdminString
_CdstvISAConfigFactoryKind_Object = MibScalar
cdstvISAConfigFactoryKind = _CdstvISAConfigFactoryKind_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 7, 2),
    _CdstvISAConfigFactoryKind_Type()
)
cdstvISAConfigFactoryKind.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigFactoryKind.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigFactoryKind.setDescription("This object specifies the Factories ID extension.")
_CdstvISAConfigContentFactory_ObjectIdentity = ObjectIdentity
cdstvISAConfigContentFactory = _CdstvISAConfigContentFactory_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 8)
)
_CdstvISAConfigContentFactoryId_Type = SnmpAdminString
_CdstvISAConfigContentFactoryId_Object = MibScalar
cdstvISAConfigContentFactoryId = _CdstvISAConfigContentFactoryId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 8, 1),
    _CdstvISAConfigContentFactoryId_Type()
)
cdstvISAConfigContentFactoryId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigContentFactoryId.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigContentFactoryId.setDescription("This object specifies the name of the CDS Content Store Factory that is registered with the OpenStream system.")
_CdstvISAConfigContentFactoryKind_Type = SnmpAdminString
_CdstvISAConfigContentFactoryKind_Object = MibScalar
cdstvISAConfigContentFactoryKind = _CdstvISAConfigContentFactoryKind_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 8, 2),
    _CdstvISAConfigContentFactoryKind_Type()
)
cdstvISAConfigContentFactoryKind.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigContentFactoryKind.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigContentFactoryKind.setDescription("This object specifies the content store factory ID extension.")
_CdstvISAConfigContentChannel_ObjectIdentity = ObjectIdentity
cdstvISAConfigContentChannel = _CdstvISAConfigContentChannel_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 9)
)
_CdstvISAConfigContentChannelId_Type = SnmpAdminString
_CdstvISAConfigContentChannelId_Object = MibScalar
cdstvISAConfigContentChannelId = _CdstvISAConfigContentChannelId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 9, 1),
    _CdstvISAConfigContentChannelId_Type()
)
cdstvISAConfigContentChannelId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigContentChannelId.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigContentChannelId.setDescription("This object specifies a name that identifies the Content Event Channel where all events concerning content objects are published.")
_CdstvISAConfigContentChannelKind_Type = SnmpAdminString
_CdstvISAConfigContentChannelKind_Object = MibScalar
cdstvISAConfigContentChannelKind = _CdstvISAConfigContentChannelKind_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 9, 2),
    _CdstvISAConfigContentChannelKind_Type()
)
cdstvISAConfigContentChannelKind.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigContentChannelKind.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigContentChannelKind.setDescription("This object specifies the Event Channel Content ID extension.")
_CdstvISAConfigStreamChannel_ObjectIdentity = ObjectIdentity
cdstvISAConfigStreamChannel = _CdstvISAConfigStreamChannel_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 10)
)
_CdstvISAConfigStreamChannelId_Type = SnmpAdminString
_CdstvISAConfigStreamChannelId_Object = MibScalar
cdstvISAConfigStreamChannelId = _CdstvISAConfigStreamChannelId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 10, 1),
    _CdstvISAConfigStreamChannelId_Type()
)
cdstvISAConfigStreamChannelId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigStreamChannelId.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigStreamChannelId.setDescription("This object specifies a name that identifies the Stream Event Channel where all events concerning stream objects are published.")
_CdstvISAConfigStreamChannelKind_Type = SnmpAdminString
_CdstvISAConfigStreamChannelKind_Object = MibScalar
cdstvISAConfigStreamChannelKind = _CdstvISAConfigStreamChannelKind_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 10, 2),
    _CdstvISAConfigStreamChannelKind_Type()
)
cdstvISAConfigStreamChannelKind.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigStreamChannelKind.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigStreamChannelKind.setDescription("This object specifies the Event Channel Stream ID extension.")
_CdstvISAConfigEventChannel_ObjectIdentity = ObjectIdentity
cdstvISAConfigEventChannel = _CdstvISAConfigEventChannel_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 11)
)
_CdstvISAConfigEventChannelId_Type = SnmpAdminString
_CdstvISAConfigEventChannelId_Object = MibScalar
cdstvISAConfigEventChannelId = _CdstvISAConfigEventChannelId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 11, 1),
    _CdstvISAConfigEventChannelId_Type()
)
cdstvISAConfigEventChannelId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigEventChannelId.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigEventChannelId.setDescription("This object specifies a name that identifies the root directory of the Event Channel where all event channels need to register.")
_CdstvISAConfigEventChannelKind_Type = SnmpAdminString
_CdstvISAConfigEventChannelKind_Object = MibScalar
cdstvISAConfigEventChannelKind = _CdstvISAConfigEventChannelKind_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 11, 2),
    _CdstvISAConfigEventChannelKind_Type()
)
cdstvISAConfigEventChannelKind.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigEventChannelKind.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigEventChannelKind.setDescription("This object specifies the directory extension of the Event Channel ID.")
_CdstvISAConfigEventChannelFactory_Type = SnmpAdminString
_CdstvISAConfigEventChannelFactory_Object = MibScalar
cdstvISAConfigEventChannelFactory = _CdstvISAConfigEventChannelFactory_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 11, 3),
    _CdstvISAConfigEventChannelFactory_Type()
)
cdstvISAConfigEventChannelFactory.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigEventChannelFactory.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigEventChannelFactory.setDescription("This object specifies a name that identifies the Event Channel Factory which is used to create event channels, and resolves the Notification Service name.")
_CdstvISAConfigFTP_ObjectIdentity = ObjectIdentity
cdstvISAConfigFTP = _CdstvISAConfigFTP_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 12)
)
_CdstvISAConfigFTPClientPort_Type = InetPortNumber
_CdstvISAConfigFTPClientPort_Object = MibScalar
cdstvISAConfigFTPClientPort = _CdstvISAConfigFTPClientPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 12, 1),
    _CdstvISAConfigFTPClientPort_Type()
)
cdstvISAConfigFTPClientPort.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigFTPClientPort.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigFTPClientPort.setDescription("This object specifies the port used when the Vault receives a request from the OpenStream system to act as an FTP client and sends an FTP get command to the content provider acting as an FTP server.")
_CdstvISAConfigFTPServerPort_Type = InetPortNumber
_CdstvISAConfigFTPServerPort_Object = MibScalar
cdstvISAConfigFTPServerPort = _CdstvISAConfigFTPServerPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 12, 2),
    _CdstvISAConfigFTPServerPort_Type()
)
cdstvISAConfigFTPServerPort.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigFTPServerPort.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigFTPServerPort.setDescription("This object specifies the port used when the Vault receives a request from the OpenStream system to act as an FTP server and receives an FTP put command from the content provider acting as an FTP client.")
_CdstvISAConfigFTPServerOutPort_Type = InetPortNumber
_CdstvISAConfigFTPServerOutPort_Object = MibScalar
cdstvISAConfigFTPServerOutPort = _CdstvISAConfigFTPServerOutPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 12, 3),
    _CdstvISAConfigFTPServerOutPort_Type()
)
cdstvISAConfigFTPServerOutPort.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigFTPServerOutPort.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigFTPServerOutPort.setDescription("This object specifies the configured ISA FTP Server Out Port.")
_CdstvISAConfigFTPClientNumAttempts_Type = Unsigned32
_CdstvISAConfigFTPClientNumAttempts_Object = MibScalar
cdstvISAConfigFTPClientNumAttempts = _CdstvISAConfigFTPClientNumAttempts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 12, 4),
    _CdstvISAConfigFTPClientNumAttempts_Type()
)
cdstvISAConfigFTPClientNumAttempts.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigFTPClientNumAttempts.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigFTPClientNumAttempts.setDescription("This object specifies the number of times the FTP client attempts to transfer the content file.")
_CdstvISAConfigFTPPollTimeout_Type = TimeIntervalSec
_CdstvISAConfigFTPPollTimeout_Object = MibScalar
cdstvISAConfigFTPPollTimeout = _CdstvISAConfigFTPPollTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 12, 5),
    _CdstvISAConfigFTPPollTimeout_Type()
)
cdstvISAConfigFTPPollTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigFTPPollTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigFTPPollTimeout.setDescription("This object specifies the idle seconds allowed before an FTP download is disconnected.")
_CdstvISAConfigLSCP_ObjectIdentity = ObjectIdentity
cdstvISAConfigLSCP = _CdstvISAConfigLSCP_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 13)
)
_CdstvISAConfigLscpServerPort_Type = InetPortNumber
_CdstvISAConfigLscpServerPort_Object = MibScalar
cdstvISAConfigLscpServerPort = _CdstvISAConfigLscpServerPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 13, 1),
    _CdstvISAConfigLscpServerPort_Type()
)
cdstvISAConfigLscpServerPort.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigLscpServerPort.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigLscpServerPort.setDescription("This object specifies the port on the Streamer that is listening for LSCP commands from the set-top box.")
_CdstvISAConfigLscpResponsePadding_Type = TruthValue
_CdstvISAConfigLscpResponsePadding_Object = MibScalar
cdstvISAConfigLscpResponsePadding = _CdstvISAConfigLscpResponsePadding_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 13, 2),
    _CdstvISAConfigLscpResponsePadding_Type()
)
cdstvISAConfigLscpResponsePadding.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigLscpResponsePadding.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigLscpResponsePadding.setDescription("This object specifies whether LSCP response padding is enabled. When enabled, three blank bytes are added to the end of the LSCP response. 'true' - LSCP response padding is enabled. 'false' - LSCP response padding is disabled.")


class _CdstvISAConfigfMsaLscpClientProto_Type(Integer32):
    """Custom type cdstvISAConfigfMsaLscpClientProto based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7)
        )
    )
    namedValues = NamedValues(
        *(("tvguide", 1),
          ("rti", 2),
          ("vodlink", 3),
          ("cv", 4),
          ("cisco", 5),
          ("ttv", 6),
          ("lscppauseateos", 7))
    )


_CdstvISAConfigfMsaLscpClientProto_Type.__name__ = "Integer32"
_CdstvISAConfigfMsaLscpClientProto_Object = MibScalar
cdstvISAConfigfMsaLscpClientProto = _CdstvISAConfigfMsaLscpClientProto_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 1, 13, 3),
    _CdstvISAConfigfMsaLscpClientProto_Type()
)
cdstvISAConfigfMsaLscpClientProto.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvISAConfigfMsaLscpClientProto.setStatus("current")
if mibBuilder.loadTexts:
    cdstvISAConfigfMsaLscpClientProto.setDescription("This object specifies the way LSCP clients communicate with the Streamer. Possible options are: tvguide(1) - TV Guide rti(2) - RTI vodlink(3) - VOD Link cv(4) - CableVision cisco(5) - Cisco ttv(6) - TTV lscppauseateos(7) - LSCP Pause at EOS")
_CiscoCdstvIsaMIBConform_ObjectIdentity = ObjectIdentity
ciscoCdstvIsaMIBConform = _CiscoCdstvIsaMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 2)
)
_CiscoCdstvIsaMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoCdstvIsaMIBCompliances = _CiscoCdstvIsaMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 2, 1)
)
_CiscoCdstvIsaMIBGroups_ObjectIdentity = ObjectIdentity
ciscoCdstvIsaMIBGroups = _CiscoCdstvIsaMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 2, 2)
)

# Managed Objects groups

ciscoCdstvIsaGeneralGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 2, 2, 1)
)
ciscoCdstvIsaGeneralGroup.setObjects(
      *(("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigFileName"),
        ("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigWebServicePort"),
        ("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigMSAEnabled"),
        ("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigTmeEnabled"),
        ("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigLoadQueryInterval"),
        ("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigPlayNumThreads"),
        ("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigResourceMgrServiceName"),
        ("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigServicePollTime"),
        ("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigPreEncryptionEnabled"),
        ("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigSessionGatewayID"))
)
if mibBuilder.loadTexts:
    ciscoCdstvIsaGeneralGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoCdstvIsaGeneralGroup.setDescription("A collection of objects that provide general ISA configuration information. ciscoCdstvIsaGeneralGroup object is superseded by ciscoCdstvIsaGeneralGroup2.")

ciscoCdstvIsaContentServiceGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 2, 2, 2)
)
ciscoCdstvIsaContentServiceGroup.setObjects(
      *(("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigContentServiceMasterIpType"),
        ("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigContentServiceMasterIp"),
        ("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigContentServiceMasterPort"))
)
if mibBuilder.loadTexts:
    ciscoCdstvIsaContentServiceGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCdstvIsaContentServiceGroup.setDescription("A collection of objects that provide ISA Content Service configuration information.")

ciscoCdstvIsaStreamServiceGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 2, 2, 3)
)
ciscoCdstvIsaStreamServiceGroup.setObjects(
      *(("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigStreamServiceMasterIpType"),
        ("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigStreamServiceMasterIp"),
        ("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigStreamServiceMasterPort"),
        ("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigStreamServiceId"),
        ("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigStreamServiceKind"),
        ("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigMasterNumThreads"),
        ("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigStreamSourceIPConfig"),
        ("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigStreamSourcePort"),
        ("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigStreamingMode"),
        ("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigStreamHeadendIdType"),
        ("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigStreamHeadendId"),
        ("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigStreamTimeout"))
)
if mibBuilder.loadTexts:
    ciscoCdstvIsaStreamServiceGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCdstvIsaStreamServiceGroup.setDescription("A collection of objects that provide ISA Stream Service configuration information.")

ciscoCdstvIsaNamingServiceGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 2, 2, 4)
)
ciscoCdstvIsaNamingServiceGroup.setObjects(
      *(("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigNamingServiceIpType"),
        ("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigNamingServiceIp"),
        ("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigNamingServicePort"))
)
if mibBuilder.loadTexts:
    ciscoCdstvIsaNamingServiceGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCdstvIsaNamingServiceGroup.setDescription("A collection of objects that provide ISA Naming Service configuration information.")

ciscoCdstvIsaNotifyServiceGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 2, 2, 5)
)
ciscoCdstvIsaNotifyServiceGroup.setObjects(
      *(("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigNotifyServiceIpType"),
        ("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigNotifyServiceIp"),
        ("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigNotifyServicePort"),
        ("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigNotifyServiceFactory"))
)
if mibBuilder.loadTexts:
    ciscoCdstvIsaNotifyServiceGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCdstvIsaNotifyServiceGroup.setDescription("A collection of objects that provide ISA Notify Service configuration information.")

ciscoCdstvIsaContentStoreGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 2, 2, 6)
)
ciscoCdstvIsaContentStoreGroup.setObjects(
      *(("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigContentStoreName"),
        ("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigContentStoreKind"),
        ("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigContentNumThreads"))
)
if mibBuilder.loadTexts:
    ciscoCdstvIsaContentStoreGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCdstvIsaContentStoreGroup.setDescription("A collection of objects that provide ISA Content Store configuration information.")

ciscoCdstvIsaFactoryGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 2, 2, 7)
)
ciscoCdstvIsaFactoryGroup.setObjects(
      *(("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigFactoryId"),
        ("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigFactoryKind"))
)
if mibBuilder.loadTexts:
    ciscoCdstvIsaFactoryGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCdstvIsaFactoryGroup.setDescription("A collection of objects that provide ISA factory configuration information.")

ciscoCdstvIsaContentFactoryGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 2, 2, 8)
)
ciscoCdstvIsaContentFactoryGroup.setObjects(
      *(("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigContentFactoryId"),
        ("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigContentFactoryKind"))
)
if mibBuilder.loadTexts:
    ciscoCdstvIsaContentFactoryGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCdstvIsaContentFactoryGroup.setDescription("A collection of objects that provide ISA Content Factory configuration information.")

ciscoCdstvIsaContentChannelGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 2, 2, 9)
)
ciscoCdstvIsaContentChannelGroup.setObjects(
      *(("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigContentChannelId"),
        ("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigContentChannelKind"))
)
if mibBuilder.loadTexts:
    ciscoCdstvIsaContentChannelGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCdstvIsaContentChannelGroup.setDescription("A collection of objects that provide ISA Content Channel configuration information.")

ciscoCdstvIsaStreamChannelGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 2, 2, 10)
)
ciscoCdstvIsaStreamChannelGroup.setObjects(
      *(("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigStreamChannelId"),
        ("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigStreamChannelKind"))
)
if mibBuilder.loadTexts:
    ciscoCdstvIsaStreamChannelGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCdstvIsaStreamChannelGroup.setDescription("A collection of objects that provide ISA Stream Channel configuration information.")

ciscoCdstvIsaEventChannelGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 2, 2, 11)
)
ciscoCdstvIsaEventChannelGroup.setObjects(
      *(("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigEventChannelId"),
        ("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigEventChannelKind"),
        ("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigEventChannelFactory"))
)
if mibBuilder.loadTexts:
    ciscoCdstvIsaEventChannelGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCdstvIsaEventChannelGroup.setDescription("A collection of objects that provide ISA Event Channel configuration information.")

ciscoCdstvIsaFtpGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 2, 2, 12)
)
ciscoCdstvIsaFtpGroup.setObjects(
      *(("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigFTPClientPort"),
        ("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigFTPServerPort"),
        ("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigFTPServerOutPort"),
        ("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigFTPClientNumAttempts"),
        ("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigFTPPollTimeout"))
)
if mibBuilder.loadTexts:
    ciscoCdstvIsaFtpGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCdstvIsaFtpGroup.setDescription("A collection of objects that provide ISA FTP configuration information.")

ciscoCdstvIsaLscpGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 2, 2, 13)
)
ciscoCdstvIsaLscpGroup.setObjects(
      *(("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigLscpServerPort"),
        ("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigLscpResponsePadding"),
        ("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigfMsaLscpClientProto"))
)
if mibBuilder.loadTexts:
    ciscoCdstvIsaLscpGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCdstvIsaLscpGroup.setDescription("A collection of objects that provide ISA LSCP configuration information.")

ciscoCdstvIsaGeneralGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 2, 2, 14)
)
ciscoCdstvIsaGeneralGroup2.setObjects(
      *(("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigFileName"),
        ("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigWebServicePort"),
        ("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigMSAEnabled"),
        ("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigLoadQueryInterval"),
        ("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigPlayNumThreads"),
        ("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigResourceMgrServiceName"),
        ("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigServicePollTime"),
        ("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigPreEncryptionEnabled"),
        ("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigSessionGatewayID"),
        ("CISCO-CDSTV-ISA-MIB", "cdstvISAConfigTmeStatus"))
)
if mibBuilder.loadTexts:
    ciscoCdstvIsaGeneralGroup2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCdstvIsaGeneralGroup2.setDescription("A collection of objects that provide general ISA configuration information.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoCdstvIsaMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 2, 1, 1)
)
ciscoCdstvIsaMIBCompliance.setObjects(
      *(("CISCO-CDSTV-ISA-MIB", "ciscoCdstvIsaGeneralGroup"),
        ("CISCO-CDSTV-ISA-MIB", "ciscoCdstvIsaContentServiceGroup"),
        ("CISCO-CDSTV-ISA-MIB", "ciscoCdstvIsaStreamServiceGroup"),
        ("CISCO-CDSTV-ISA-MIB", "ciscoCdstvIsaNamingServiceGroup"),
        ("CISCO-CDSTV-ISA-MIB", "ciscoCdstvIsaNotifyServiceGroup"),
        ("CISCO-CDSTV-ISA-MIB", "ciscoCdstvIsaContentStoreGroup"),
        ("CISCO-CDSTV-ISA-MIB", "ciscoCdstvIsaFactoryGroup"),
        ("CISCO-CDSTV-ISA-MIB", "ciscoCdstvIsaContentFactoryGroup"),
        ("CISCO-CDSTV-ISA-MIB", "ciscoCdstvIsaContentChannelGroup"),
        ("CISCO-CDSTV-ISA-MIB", "ciscoCdstvIsaStreamChannelGroup"),
        ("CISCO-CDSTV-ISA-MIB", "ciscoCdstvIsaEventChannelGroup"),
        ("CISCO-CDSTV-ISA-MIB", "ciscoCdstvIsaFtpGroup"),
        ("CISCO-CDSTV-ISA-MIB", "ciscoCdstvIsaLscpGroup"))
)
if mibBuilder.loadTexts:
    ciscoCdstvIsaMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoCdstvIsaMIBCompliance.setDescription("The compliance statement for the entities which implement the Cisco CDS TV ISA MIB.")

ciscoCdstvIsaMIBCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 755, 2, 1, 2)
)
ciscoCdstvIsaMIBCompliance2.setObjects(
      *(("CISCO-CDSTV-ISA-MIB", "ciscoCdstvIsaContentServiceGroup"),
        ("CISCO-CDSTV-ISA-MIB", "ciscoCdstvIsaStreamServiceGroup"),
        ("CISCO-CDSTV-ISA-MIB", "ciscoCdstvIsaNamingServiceGroup"),
        ("CISCO-CDSTV-ISA-MIB", "ciscoCdstvIsaNotifyServiceGroup"),
        ("CISCO-CDSTV-ISA-MIB", "ciscoCdstvIsaContentStoreGroup"),
        ("CISCO-CDSTV-ISA-MIB", "ciscoCdstvIsaFactoryGroup"),
        ("CISCO-CDSTV-ISA-MIB", "ciscoCdstvIsaContentFactoryGroup"),
        ("CISCO-CDSTV-ISA-MIB", "ciscoCdstvIsaContentChannelGroup"),
        ("CISCO-CDSTV-ISA-MIB", "ciscoCdstvIsaStreamChannelGroup"),
        ("CISCO-CDSTV-ISA-MIB", "ciscoCdstvIsaEventChannelGroup"),
        ("CISCO-CDSTV-ISA-MIB", "ciscoCdstvIsaFtpGroup"),
        ("CISCO-CDSTV-ISA-MIB", "ciscoCdstvIsaLscpGroup"),
        ("CISCO-CDSTV-ISA-MIB", "ciscoCdstvIsaGeneralGroup2"))
)
if mibBuilder.loadTexts:
    ciscoCdstvIsaMIBCompliance2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCdstvIsaMIBCompliance2.setDescription("The compliance statement for the entities which implement the Cisco CDS TV ISA MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CDSTV-ISA-MIB",
    **{"ciscoCdstvIsaMIB": ciscoCdstvIsaMIB,
       "ciscoCdstvIsaMIBNotifs": ciscoCdstvIsaMIBNotifs,
       "ciscoCdstvIsaMIBObjects": ciscoCdstvIsaMIBObjects,
       "cdstvISAConfigGeneral": cdstvISAConfigGeneral,
       "cdstvISAConfigFileName": cdstvISAConfigFileName,
       "cdstvISAConfigWebServicePort": cdstvISAConfigWebServicePort,
       "cdstvISAConfigMSAEnabled": cdstvISAConfigMSAEnabled,
       "cdstvISAConfigTmeEnabled": cdstvISAConfigTmeEnabled,
       "cdstvISAConfigLoadQueryInterval": cdstvISAConfigLoadQueryInterval,
       "cdstvISAConfigPlayNumThreads": cdstvISAConfigPlayNumThreads,
       "cdstvISAConfigResourceMgrServiceName": cdstvISAConfigResourceMgrServiceName,
       "cdstvISAConfigServicePollTime": cdstvISAConfigServicePollTime,
       "cdstvISAConfigPreEncryptionEnabled": cdstvISAConfigPreEncryptionEnabled,
       "cdstvISAConfigSessionGatewayTable": cdstvISAConfigSessionGatewayTable,
       "cdstvISAConfigSessionGatewayEntry": cdstvISAConfigSessionGatewayEntry,
       "cdstvISAConfigSessionGatewayIndex": cdstvISAConfigSessionGatewayIndex,
       "cdstvISAConfigSessionGatewayID": cdstvISAConfigSessionGatewayID,
       "cdstvISAConfigTmeStatus": cdstvISAConfigTmeStatus,
       "cdstvISAConfigContentService": cdstvISAConfigContentService,
       "cdstvISAConfigContentServiceMasterIpType": cdstvISAConfigContentServiceMasterIpType,
       "cdstvISAConfigContentServiceMasterIp": cdstvISAConfigContentServiceMasterIp,
       "cdstvISAConfigContentServiceMasterPort": cdstvISAConfigContentServiceMasterPort,
       "cdstvISAConfigStreamService": cdstvISAConfigStreamService,
       "cdstvISAConfigStreamServiceMasterIpType": cdstvISAConfigStreamServiceMasterIpType,
       "cdstvISAConfigStreamServiceMasterIp": cdstvISAConfigStreamServiceMasterIp,
       "cdstvISAConfigStreamServiceMasterPort": cdstvISAConfigStreamServiceMasterPort,
       "cdstvISAConfigStreamServiceId": cdstvISAConfigStreamServiceId,
       "cdstvISAConfigStreamServiceKind": cdstvISAConfigStreamServiceKind,
       "cdstvISAConfigMasterNumThreads": cdstvISAConfigMasterNumThreads,
       "cdstvISAConfigStreamSourceIPConfig": cdstvISAConfigStreamSourceIPConfig,
       "cdstvISAConfigStreamSourcePort": cdstvISAConfigStreamSourcePort,
       "cdstvISAConfigStreamingMode": cdstvISAConfigStreamingMode,
       "cdstvISAConfigStreamHeadendIdType": cdstvISAConfigStreamHeadendIdType,
       "cdstvISAConfigStreamHeadendId": cdstvISAConfigStreamHeadendId,
       "cdstvISAConfigStreamTimeout": cdstvISAConfigStreamTimeout,
       "cdstvISAConfigNamingService": cdstvISAConfigNamingService,
       "cdstvISAConfigNamingServiceIpType": cdstvISAConfigNamingServiceIpType,
       "cdstvISAConfigNamingServiceIp": cdstvISAConfigNamingServiceIp,
       "cdstvISAConfigNamingServicePort": cdstvISAConfigNamingServicePort,
       "cdstvISAConfigNotifyService": cdstvISAConfigNotifyService,
       "cdstvISAConfigNotifyServiceIpType": cdstvISAConfigNotifyServiceIpType,
       "cdstvISAConfigNotifyServiceIp": cdstvISAConfigNotifyServiceIp,
       "cdstvISAConfigNotifyServicePort": cdstvISAConfigNotifyServicePort,
       "cdstvISAConfigNotifyServiceFactory": cdstvISAConfigNotifyServiceFactory,
       "cdstvISAConfigContentStore": cdstvISAConfigContentStore,
       "cdstvISAConfigContentStoreName": cdstvISAConfigContentStoreName,
       "cdstvISAConfigContentStoreKind": cdstvISAConfigContentStoreKind,
       "cdstvISAConfigContentNumThreads": cdstvISAConfigContentNumThreads,
       "cdstvISAConfigFactory": cdstvISAConfigFactory,
       "cdstvISAConfigFactoryId": cdstvISAConfigFactoryId,
       "cdstvISAConfigFactoryKind": cdstvISAConfigFactoryKind,
       "cdstvISAConfigContentFactory": cdstvISAConfigContentFactory,
       "cdstvISAConfigContentFactoryId": cdstvISAConfigContentFactoryId,
       "cdstvISAConfigContentFactoryKind": cdstvISAConfigContentFactoryKind,
       "cdstvISAConfigContentChannel": cdstvISAConfigContentChannel,
       "cdstvISAConfigContentChannelId": cdstvISAConfigContentChannelId,
       "cdstvISAConfigContentChannelKind": cdstvISAConfigContentChannelKind,
       "cdstvISAConfigStreamChannel": cdstvISAConfigStreamChannel,
       "cdstvISAConfigStreamChannelId": cdstvISAConfigStreamChannelId,
       "cdstvISAConfigStreamChannelKind": cdstvISAConfigStreamChannelKind,
       "cdstvISAConfigEventChannel": cdstvISAConfigEventChannel,
       "cdstvISAConfigEventChannelId": cdstvISAConfigEventChannelId,
       "cdstvISAConfigEventChannelKind": cdstvISAConfigEventChannelKind,
       "cdstvISAConfigEventChannelFactory": cdstvISAConfigEventChannelFactory,
       "cdstvISAConfigFTP": cdstvISAConfigFTP,
       "cdstvISAConfigFTPClientPort": cdstvISAConfigFTPClientPort,
       "cdstvISAConfigFTPServerPort": cdstvISAConfigFTPServerPort,
       "cdstvISAConfigFTPServerOutPort": cdstvISAConfigFTPServerOutPort,
       "cdstvISAConfigFTPClientNumAttempts": cdstvISAConfigFTPClientNumAttempts,
       "cdstvISAConfigFTPPollTimeout": cdstvISAConfigFTPPollTimeout,
       "cdstvISAConfigLSCP": cdstvISAConfigLSCP,
       "cdstvISAConfigLscpServerPort": cdstvISAConfigLscpServerPort,
       "cdstvISAConfigLscpResponsePadding": cdstvISAConfigLscpResponsePadding,
       "cdstvISAConfigfMsaLscpClientProto": cdstvISAConfigfMsaLscpClientProto,
       "ciscoCdstvIsaMIBConform": ciscoCdstvIsaMIBConform,
       "ciscoCdstvIsaMIBCompliances": ciscoCdstvIsaMIBCompliances,
       "ciscoCdstvIsaMIBCompliance": ciscoCdstvIsaMIBCompliance,
       "ciscoCdstvIsaMIBCompliance2": ciscoCdstvIsaMIBCompliance2,
       "ciscoCdstvIsaMIBGroups": ciscoCdstvIsaMIBGroups,
       "ciscoCdstvIsaGeneralGroup": ciscoCdstvIsaGeneralGroup,
       "ciscoCdstvIsaContentServiceGroup": ciscoCdstvIsaContentServiceGroup,
       "ciscoCdstvIsaStreamServiceGroup": ciscoCdstvIsaStreamServiceGroup,
       "ciscoCdstvIsaNamingServiceGroup": ciscoCdstvIsaNamingServiceGroup,
       "ciscoCdstvIsaNotifyServiceGroup": ciscoCdstvIsaNotifyServiceGroup,
       "ciscoCdstvIsaContentStoreGroup": ciscoCdstvIsaContentStoreGroup,
       "ciscoCdstvIsaFactoryGroup": ciscoCdstvIsaFactoryGroup,
       "ciscoCdstvIsaContentFactoryGroup": ciscoCdstvIsaContentFactoryGroup,
       "ciscoCdstvIsaContentChannelGroup": ciscoCdstvIsaContentChannelGroup,
       "ciscoCdstvIsaStreamChannelGroup": ciscoCdstvIsaStreamChannelGroup,
       "ciscoCdstvIsaEventChannelGroup": ciscoCdstvIsaEventChannelGroup,
       "ciscoCdstvIsaFtpGroup": ciscoCdstvIsaFtpGroup,
       "ciscoCdstvIsaLscpGroup": ciscoCdstvIsaLscpGroup,
       "ciscoCdstvIsaGeneralGroup2": ciscoCdstvIsaGeneralGroup2}
)
