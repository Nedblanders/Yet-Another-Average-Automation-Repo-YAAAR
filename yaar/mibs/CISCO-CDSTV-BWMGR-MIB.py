# SNMP MIB module (CISCO-CDSTV-BWMGR-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CDSTV-BWMGR-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:09:31 2026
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

ciscoCdstvBwmgrMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 749)
)
if mibBuilder.loadTexts:
    ciscoCdstvBwmgrMIB.setRevisions(
        ("2010-06-24 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoCdstvBwmgrMIB.setLastUpdated("201006240000Z")
if mibBuilder.loadTexts:
    ciscoCdstvBwmgrMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoCdstvBwmgrMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-cds@cisco.com")
if mibBuilder.loadTexts:
    ciscoCdstvBwmgrMIB.setDescription("This MIB module defines Bandwidth Manager configuration objects that facilitate the management of the Cisco Content Delivery System for TV (CDS-TV) product family. CDS-TV is a suite of products and software applications providing ingest, storage, caching, streaming, playout and on-demand delivery of video to television or set-top-box clients. The Bandwidth Manager runs on the master streamer and keeps track of allocated streams and VOD network resources. Abbreviations: CCP Cache Control Protocol CDS Content Delivery System CORBA Common Object Request Broker Architecture ISA Interactive Services Architecture ISV Integrated Streamer-Vault FSI File Service Interface FTP File Transfer Protocol MPEG Motion Picture Experts Group MSA Managed Services Architecture RTSP Real-Time Streaming Protocol SOAP Simple Object Access Protocol STB Set-Top Box VOD Video On-Demand Common terms: Catcher: Device responsible for receiving content (typically via satellite dishes and antennae) from content providers or from a Headend-In-The-Sky. Content Ingest: Acquisition of content from a source such as a catcher or an FTP server for storing it locally and making it available to streamers as needed. Device Roles: Vault: Content delivery application responsible for ingesting and storing video content and making it available to streamers and/or caching nodes. Caching Nodes: Content delivery application responsible for caching content from vault (using CCP) and then streaming content out to streamers over HTTP or CCP. Streamer: Content delivery application responsible for streaming video out to STB's. ISV: Content delivery application capable of acting as both a vault and as a streamer in a single device.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoCdstvBWMgrMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoCdstvBWMgrMIBNotifs = _CiscoCdstvBWMgrMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 749, 0)
)
_CiscoCdstvBWMgrMIBObjects_ObjectIdentity = ObjectIdentity
ciscoCdstvBWMgrMIBObjects = _CiscoCdstvBWMgrMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 749, 1)
)
_CdstvBWMgrAddressType_Type = InetAddressType
_CdstvBWMgrAddressType_Object = MibScalar
cdstvBWMgrAddressType = _CdstvBWMgrAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 749, 1, 1),
    _CdstvBWMgrAddressType_Type()
)
cdstvBWMgrAddressType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvBWMgrAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cdstvBWMgrAddressType.setDescription("This object specifies the type of address used by the Bandwidth Manager. The address is specified by cdstvBWMgrAddress.")
_CdstvBWMgrAddress_Type = InetAddress
_CdstvBWMgrAddress_Object = MibScalar
cdstvBWMgrAddress = _CdstvBWMgrAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 749, 1, 2),
    _CdstvBWMgrAddress_Type()
)
cdstvBWMgrAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvBWMgrAddress.setStatus("current")
if mibBuilder.loadTexts:
    cdstvBWMgrAddress.setDescription("This object specifies the address used by the Bandwidth Manager. The type of the address is specified by cdstvBWMgrAddressType.")


class _CdstvBWMgrPort_Type(InetPortNumber):
    """Custom type cdstvBWMgrPort based on InetPortNumber"""
    defaultValue = 7791

    subtypeSpec = InetPortNumber.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CdstvBWMgrPort_Type.__name__ = "InetPortNumber"
_CdstvBWMgrPort_Object = MibScalar
cdstvBWMgrPort = _CdstvBWMgrPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 749, 1, 3),
    _CdstvBWMgrPort_Type()
)
cdstvBWMgrPort.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvBWMgrPort.setStatus("current")
if mibBuilder.loadTexts:
    cdstvBWMgrPort.setDescription("This object specifies the port number to listen on for incoming connections from the RTSP server.")


class _CdstvBWMgrDatabaseThreadPool_Type(Unsigned32):
    """Custom type cdstvBWMgrDatabaseThreadPool based on Unsigned32"""
    defaultValue = 10

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10000),
    )


_CdstvBWMgrDatabaseThreadPool_Type.__name__ = "Unsigned32"
_CdstvBWMgrDatabaseThreadPool_Object = MibScalar
cdstvBWMgrDatabaseThreadPool = _CdstvBWMgrDatabaseThreadPool_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 749, 1, 4),
    _CdstvBWMgrDatabaseThreadPool_Type()
)
cdstvBWMgrDatabaseThreadPool.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvBWMgrDatabaseThreadPool.setStatus("current")
if mibBuilder.loadTexts:
    cdstvBWMgrDatabaseThreadPool.setDescription("This object specifies the maximum number of threads in the database connection pool.")


class _CdstvBWMgrServerThreadPool_Type(Unsigned32):
    """Custom type cdstvBWMgrServerThreadPool based on Unsigned32"""
    defaultValue = 5

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10000),
    )


_CdstvBWMgrServerThreadPool_Type.__name__ = "Unsigned32"
_CdstvBWMgrServerThreadPool_Object = MibScalar
cdstvBWMgrServerThreadPool = _CdstvBWMgrServerThreadPool_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 749, 1, 5),
    _CdstvBWMgrServerThreadPool_Type()
)
cdstvBWMgrServerThreadPool.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvBWMgrServerThreadPool.setStatus("current")
if mibBuilder.loadTexts:
    cdstvBWMgrServerThreadPool.setDescription("This object specifies the maximum number of threads in the Bandwidth Manager server pool that are used to process RTSP requests for the duration of the connection.")


class _CdstvBWMgrSyncThreadPool_Type(Unsigned32):
    """Custom type cdstvBWMgrSyncThreadPool based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10000),
    )


_CdstvBWMgrSyncThreadPool_Type.__name__ = "Unsigned32"
_CdstvBWMgrSyncThreadPool_Object = MibScalar
cdstvBWMgrSyncThreadPool = _CdstvBWMgrSyncThreadPool_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 749, 1, 6),
    _CdstvBWMgrSyncThreadPool_Type()
)
cdstvBWMgrSyncThreadPool.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvBWMgrSyncThreadPool.setStatus("current")
if mibBuilder.loadTexts:
    cdstvBWMgrSyncThreadPool.setDescription("This object specifies the maximum number of threads available to synchronize sessions with the RTSP during a synchronization operation.")


class _CdstvBWMgrSyncAlarm_Type(TimeIntervalSec):
    """Custom type cdstvBWMgrSyncAlarm based on TimeIntervalSec"""
    defaultValue = 864000

    subtypeSpec = TimeIntervalSec.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(2400, 4294967295),
    )


_CdstvBWMgrSyncAlarm_Type.__name__ = "TimeIntervalSec"
_CdstvBWMgrSyncAlarm_Object = MibScalar
cdstvBWMgrSyncAlarm = _CdstvBWMgrSyncAlarm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 749, 1, 7),
    _CdstvBWMgrSyncAlarm_Type()
)
cdstvBWMgrSyncAlarm.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvBWMgrSyncAlarm.setStatus("current")
if mibBuilder.loadTexts:
    cdstvBWMgrSyncAlarm.setUnits("seconds")
if mibBuilder.loadTexts:
    cdstvBWMgrSyncAlarm.setDescription("This object specifies how often the synchronization alarm is triggered. The alarm is generated if the synchronization between RTSP client and server (typically, streamer and back-office, but varies by CDS deployment environment) fails. Note that this does not generate an SNMP notification.")
_CiscoCdstvBWMgrMIBConform_ObjectIdentity = ObjectIdentity
ciscoCdstvBWMgrMIBConform = _CiscoCdstvBWMgrMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 749, 2)
)
_CiscoCdstvBWMgrMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoCdstvBWMgrMIBCompliances = _CiscoCdstvBWMgrMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 749, 2, 1)
)
_CiscoCdstvBWMgrMIBGroups_ObjectIdentity = ObjectIdentity
ciscoCdstvBWMgrMIBGroups = _CiscoCdstvBWMgrMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 749, 2, 2)
)

# Managed Objects groups

ciscoCdstvBWMgrMIBMainObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 749, 2, 2, 1)
)
ciscoCdstvBWMgrMIBMainObjectGroup.setObjects(
      *(("CISCO-CDSTV-BWMGR-MIB", "cdstvBWMgrAddress"),
        ("CISCO-CDSTV-BWMGR-MIB", "cdstvBWMgrPort"),
        ("CISCO-CDSTV-BWMGR-MIB", "cdstvBWMgrDatabaseThreadPool"),
        ("CISCO-CDSTV-BWMGR-MIB", "cdstvBWMgrServerThreadPool"),
        ("CISCO-CDSTV-BWMGR-MIB", "cdstvBWMgrSyncThreadPool"),
        ("CISCO-CDSTV-BWMGR-MIB", "cdstvBWMgrSyncAlarm"),
        ("CISCO-CDSTV-BWMGR-MIB", "cdstvBWMgrAddressType"))
)
if mibBuilder.loadTexts:
    ciscoCdstvBWMgrMIBMainObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCdstvBWMgrMIBMainObjectGroup.setDescription("A collection of objects that provide status of bandwidth manager configuration.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoCdstvBWMgrMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 749, 2, 1, 1)
)
ciscoCdstvBWMgrMIBCompliance.setObjects(
    ("CISCO-CDSTV-BWMGR-MIB", "ciscoCdstvBWMgrMIBMainObjectGroup")
)
if mibBuilder.loadTexts:
    ciscoCdstvBWMgrMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCdstvBWMgrMIBCompliance.setDescription("The compliance statement for the entities which implement the Cisco CDS TV Bandwidth Manager MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CDSTV-BWMGR-MIB",
    **{"ciscoCdstvBwmgrMIB": ciscoCdstvBwmgrMIB,
       "ciscoCdstvBWMgrMIBNotifs": ciscoCdstvBWMgrMIBNotifs,
       "ciscoCdstvBWMgrMIBObjects": ciscoCdstvBWMgrMIBObjects,
       "cdstvBWMgrAddressType": cdstvBWMgrAddressType,
       "cdstvBWMgrAddress": cdstvBWMgrAddress,
       "cdstvBWMgrPort": cdstvBWMgrPort,
       "cdstvBWMgrDatabaseThreadPool": cdstvBWMgrDatabaseThreadPool,
       "cdstvBWMgrServerThreadPool": cdstvBWMgrServerThreadPool,
       "cdstvBWMgrSyncThreadPool": cdstvBWMgrSyncThreadPool,
       "cdstvBWMgrSyncAlarm": cdstvBWMgrSyncAlarm,
       "ciscoCdstvBWMgrMIBConform": ciscoCdstvBWMgrMIBConform,
       "ciscoCdstvBWMgrMIBCompliances": ciscoCdstvBWMgrMIBCompliances,
       "ciscoCdstvBWMgrMIBCompliance": ciscoCdstvBWMgrMIBCompliance,
       "ciscoCdstvBWMgrMIBGroups": ciscoCdstvBWMgrMIBGroups,
       "ciscoCdstvBWMgrMIBMainObjectGroup": ciscoCdstvBWMgrMIBMainObjectGroup}
)
