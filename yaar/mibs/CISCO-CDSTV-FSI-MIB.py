# SNMP MIB module (CISCO-CDSTV-FSI-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CDSTV-FSI-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:09:34 2026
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

(CiscoURLString,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoURLString")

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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoCdstvFsiMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 735)
)
if mibBuilder.loadTexts:
    ciscoCdstvFsiMIB.setRevisions(
        ("2010-05-10 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoCdstvFsiMIB.setLastUpdated("201005100000Z")
if mibBuilder.loadTexts:
    ciscoCdstvFsiMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoCdstvFsiMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-cds@cisco.com")
if mibBuilder.loadTexts:
    ciscoCdstvFsiMIB.setDescription("This MIB module defines FSI configurartion objects that faciliate the management of the Cisco Content Delivery System for TV (CDS-TV) product family. CDS-TV is a suite of products and software applications providing ingest, storage, caching, streaming, playout and on-demand delivery of video to television or set-top-box clients. Abbreviations: CDS Content Delivery System ISA Interactive Services Architecture ISV Integrated Streamer-Vault FSI File Service Interface FTP File Transfer Protocol MPEG Motion Picture Experts Group MSA Managed Services Architecture RTSP Real-Time Streaming Protocol STB Set-Top Box Common terms: Catcher: Device responsible for receiving content (typically via satellite dishes and antennae) from content providers or from a Headend-In-The-Sky. Content Ingest: Acquisition of content from a source such as a catcher or an FTP server for storing it locally and making it available to streamers as needed. Vault: Content delivery application responsible for ingesting and storing video content and making it available to streamers. Streamer: Content delivery application responsible for streaming video out to STB's.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoCdstvFsiMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoCdstvFsiMIBNotifs = _CiscoCdstvFsiMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 735, 0)
)
_CiscoCdstvFsiMIBObjects_ObjectIdentity = ObjectIdentity
ciscoCdstvFsiMIBObjects = _CiscoCdstvFsiMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 735, 1)
)
_CdstvFsiIpAddressType_Type = InetAddressType
_CdstvFsiIpAddressType_Object = MibScalar
cdstvFsiIpAddressType = _CdstvFsiIpAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 735, 1, 1),
    _CdstvFsiIpAddressType_Type()
)
cdstvFsiIpAddressType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvFsiIpAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cdstvFsiIpAddressType.setDescription("This object specifies the type of the IP address (specified by cdstvFsiIpAddress) of the vault used in FSI communications with the back office.")
_CdstvFsiIpAddress_Type = InetAddress
_CdstvFsiIpAddress_Object = MibScalar
cdstvFsiIpAddress = _CdstvFsiIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 735, 1, 2),
    _CdstvFsiIpAddress_Type()
)
cdstvFsiIpAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvFsiIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    cdstvFsiIpAddress.setDescription("This object specifies the IP address of the vault used in FSI communications with the back office. Value of 0.0.0.0 allows all Layer-3 interfaces on the vault that are available to handle incoming IP trafic such as content ingest to be used for FSI. The type of this address is determined by the value of the cdstvFsiIpAddressType object.")
_CdstvFsiServerPort_Type = InetPortNumber
_CdstvFsiServerPort_Object = MibScalar
cdstvFsiServerPort = _CdstvFsiServerPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 735, 1, 3),
    _CdstvFsiServerPort_Type()
)
cdstvFsiServerPort.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvFsiServerPort.setStatus("current")
if mibBuilder.loadTexts:
    cdstvFsiServerPort.setDescription("This object specifies the port number on the vault used in FSI communications with the back office.")
_CdstvFsiFtpClientPort_Type = InetPortNumber
_CdstvFsiFtpClientPort_Object = MibScalar
cdstvFsiFtpClientPort = _CdstvFsiFtpClientPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 735, 1, 4),
    _CdstvFsiFtpClientPort_Type()
)
cdstvFsiFtpClientPort.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvFsiFtpClientPort.setStatus("current")
if mibBuilder.loadTexts:
    cdstvFsiFtpClientPort.setDescription("This object specifies the port used by FSI communications when connecting to the catcher or other FTP server to pull content from.")
_CdstvFsiFtpOutServerPort_Type = InetPortNumber
_CdstvFsiFtpOutServerPort_Object = MibScalar
cdstvFsiFtpOutServerPort = _CdstvFsiFtpOutServerPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 735, 1, 5),
    _CdstvFsiFtpOutServerPort_Type()
)
cdstvFsiFtpOutServerPort.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvFsiFtpOutServerPort.setStatus("current")
if mibBuilder.loadTexts:
    cdstvFsiFtpOutServerPort.setDescription("This object specifies the port used by FSI communications for egress FTP out pulls from the vault.")
_CdstvFsiFtpOutLoginTTL_Type = Unsigned32
_CdstvFsiFtpOutLoginTTL_Object = MibScalar
cdstvFsiFtpOutLoginTTL = _CdstvFsiFtpOutLoginTTL_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 735, 1, 6),
    _CdstvFsiFtpOutLoginTTL_Type()
)
cdstvFsiFtpOutLoginTTL.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvFsiFtpOutLoginTTL.setStatus("current")
if mibBuilder.loadTexts:
    cdstvFsiFtpOutLoginTTL.setUnits("hops")
if mibBuilder.loadTexts:
    cdstvFsiFtpOutLoginTTL.setDescription("This object specifies the configured maximum Time To Live (TTL) that an FTP client is allowed to connect and login to the vault to perform an FTP out pull with a temporary login.")


class _CdstvFsiLogLevel_Type(Integer32):
    """Custom type cdstvFsiLogLevel based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("off", 1),
          ("low", 2),
          ("high", 3))
    )


_CdstvFsiLogLevel_Type.__name__ = "Integer32"
_CdstvFsiLogLevel_Object = MibScalar
cdstvFsiLogLevel = _CdstvFsiLogLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 735, 1, 7),
    _CdstvFsiLogLevel_Type()
)
cdstvFsiLogLevel.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvFsiLogLevel.setStatus("current")
if mibBuilder.loadTexts:
    cdstvFsiLogLevel.setDescription("This object specifies the logging level, i.e., the amount of event information logged. 'off' indicates that logging is completely disabled. 'low' indicates that only errors are logged. 'high' indicates that all errors, warnings and success messages are logged.")
_CdstvFsiContentRootPath_Type = SnmpAdminString
_CdstvFsiContentRootPath_Object = MibScalar
cdstvFsiContentRootPath = _CdstvFsiContentRootPath_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 735, 1, 8),
    _CdstvFsiContentRootPath_Type()
)
cdstvFsiContentRootPath.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvFsiContentRootPath.setStatus("current")
if mibBuilder.loadTexts:
    cdstvFsiContentRootPath.setDescription("This object specifies the root directory used to store MPEG content files on the vault, for example, '/files'.")
_CdstvFsiAsyncCallbackURL_Type = CiscoURLString
_CdstvFsiAsyncCallbackURL_Object = MibScalar
cdstvFsiAsyncCallbackURL = _CdstvFsiAsyncCallbackURL_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 735, 1, 9),
    _CdstvFsiAsyncCallbackURL_Type()
)
cdstvFsiAsyncCallbackURL.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvFsiAsyncCallbackURL.setStatus("current")
if mibBuilder.loadTexts:
    cdstvFsiAsyncCallbackURL.setDescription("This object specifies the asynchronous callback URL used in the recording completion FSI notification which is sent out when a scheduled recording completes its capture. This URL is basically used to tell the client the recording is completed.")
_CiscoCdstvFsiMIBConform_ObjectIdentity = ObjectIdentity
ciscoCdstvFsiMIBConform = _CiscoCdstvFsiMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 735, 2)
)
_CiscoCdstvFsiMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoCdstvFsiMIBCompliances = _CiscoCdstvFsiMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 735, 2, 1)
)
_CiscoCdstvFsiMIBGroups_ObjectIdentity = ObjectIdentity
ciscoCdstvFsiMIBGroups = _CiscoCdstvFsiMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 735, 2, 2)
)

# Managed Objects groups

ciscoCdstvFsiMIBMainObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 735, 2, 2, 1)
)
ciscoCdstvFsiMIBMainObjectGroup.setObjects(
      *(("CISCO-CDSTV-FSI-MIB", "cdstvFsiIpAddress"),
        ("CISCO-CDSTV-FSI-MIB", "cdstvFsiServerPort"),
        ("CISCO-CDSTV-FSI-MIB", "cdstvFsiFtpClientPort"),
        ("CISCO-CDSTV-FSI-MIB", "cdstvFsiFtpOutServerPort"),
        ("CISCO-CDSTV-FSI-MIB", "cdstvFsiFtpOutLoginTTL"),
        ("CISCO-CDSTV-FSI-MIB", "cdstvFsiLogLevel"),
        ("CISCO-CDSTV-FSI-MIB", "cdstvFsiContentRootPath"),
        ("CISCO-CDSTV-FSI-MIB", "cdstvFsiAsyncCallbackURL"),
        ("CISCO-CDSTV-FSI-MIB", "cdstvFsiIpAddressType"))
)
if mibBuilder.loadTexts:
    ciscoCdstvFsiMIBMainObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCdstvFsiMIBMainObjectGroup.setDescription("A collection of objects which provides FSI configuration.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoCdstvFsiMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 735, 2, 1, 1)
)
ciscoCdstvFsiMIBCompliance.setObjects(
    ("CISCO-CDSTV-FSI-MIB", "ciscoCdstvFsiMIBMainObjectGroup")
)
if mibBuilder.loadTexts:
    ciscoCdstvFsiMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCdstvFsiMIBCompliance.setDescription("The compliance statement for CISCO-CDSTV-FSI-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CDSTV-FSI-MIB",
    **{"ciscoCdstvFsiMIB": ciscoCdstvFsiMIB,
       "ciscoCdstvFsiMIBNotifs": ciscoCdstvFsiMIBNotifs,
       "ciscoCdstvFsiMIBObjects": ciscoCdstvFsiMIBObjects,
       "cdstvFsiIpAddressType": cdstvFsiIpAddressType,
       "cdstvFsiIpAddress": cdstvFsiIpAddress,
       "cdstvFsiServerPort": cdstvFsiServerPort,
       "cdstvFsiFtpClientPort": cdstvFsiFtpClientPort,
       "cdstvFsiFtpOutServerPort": cdstvFsiFtpOutServerPort,
       "cdstvFsiFtpOutLoginTTL": cdstvFsiFtpOutLoginTTL,
       "cdstvFsiLogLevel": cdstvFsiLogLevel,
       "cdstvFsiContentRootPath": cdstvFsiContentRootPath,
       "cdstvFsiAsyncCallbackURL": cdstvFsiAsyncCallbackURL,
       "ciscoCdstvFsiMIBConform": ciscoCdstvFsiMIBConform,
       "ciscoCdstvFsiMIBCompliances": ciscoCdstvFsiMIBCompliances,
       "ciscoCdstvFsiMIBCompliance": ciscoCdstvFsiMIBCompliance,
       "ciscoCdstvFsiMIBGroups": ciscoCdstvFsiMIBGroups,
       "ciscoCdstvFsiMIBMainObjectGroup": ciscoCdstvFsiMIBMainObjectGroup}
)
