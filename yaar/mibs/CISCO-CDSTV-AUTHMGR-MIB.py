# SNMP MIB module (CISCO-CDSTV-AUTHMGR-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CDSTV-AUTHMGR-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:09:29 2026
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

(CiscoURLStringOrEmpty,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoURLStringOrEmpty")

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

ciscoCdstvAuthmgrMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 751)
)
if mibBuilder.loadTexts:
    ciscoCdstvAuthmgrMIB.setRevisions(
        ("2010-07-20 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoCdstvAuthmgrMIB.setLastUpdated("201007200000Z")
if mibBuilder.loadTexts:
    ciscoCdstvAuthmgrMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoCdstvAuthmgrMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-cds@cisco.com")
if mibBuilder.loadTexts:
    ciscoCdstvAuthmgrMIB.setDescription("This MIB module defines objects that describe the configuration of the authentication manager for the Cisco Content Delivery System for TV (CDS-TV). CDS-TV is a suite of products and software applications providing ingest, storage, caching, streaming, playout and on-demand delivery of video to television or set-top-box clients. Authentication Manager is an optional feature of CDS-TV and is only for specific RTSP environments (EventIS). The Authentication Manager communicates with the back-office to validate a request received from a set-top box before setting up a session. Abbreviations: CCP Cache Control Protocol CDS Content Delivery System CORBA Common Object Request Broker Architecture ISA Interactive Services Architecture ISV Integrated Streamer-Vault FSI File Service Interface FTP File Transfer Protocol MPEG Motion Picture Experts Group MSA Managed Services Architecture QAM Quadrature Amplitude Modulation RTSP Real-Time Streaming Protocol SOAP Simple Object Access Protocol STB Set-Top Box VOD Video On-Demand Common terms: Catcher: Device responsible for receiving content (typically via satellite dishes and antennae) from content providers or from a Headend-In-The-Sky. Content Ingest: Acquisition of content from a source such as a catcher or an FTP server for storing it locally and making it available to streamers as needed. TRAXIS: A part of the proprietary EventIS VOD back-office solution for transaction, session and resource management that communicates with VOD client applications, edge QAM devices, video servers and conditional access systems. Device Roles: Vault: Content delivery application responsible for ingesting and storing video content and making it available to streamers and/or caching nodes. Caching Nodes: Content delivery application responsible for caching content from vault (using CCP) and then streaming content out to streamers over HTTP or CCP. Streamer: Content delivery application responsible for streaming video out to STB's. ISV: Content delivery application capable of acting as both a vault and as a streamer in a single device.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoCdstvAuthMgrMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoCdstvAuthMgrMIBNotifs = _CiscoCdstvAuthMgrMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 751, 0)
)
_CiscoCdstvAuthMgrMIBObjects_ObjectIdentity = ObjectIdentity
ciscoCdstvAuthMgrMIBObjects = _CiscoCdstvAuthMgrMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 751, 1)
)
_CdstvAuthMgrAddressType_Type = InetAddressType
_CdstvAuthMgrAddressType_Object = MibScalar
cdstvAuthMgrAddressType = _CdstvAuthMgrAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 751, 1, 1),
    _CdstvAuthMgrAddressType_Type()
)
cdstvAuthMgrAddressType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvAuthMgrAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cdstvAuthMgrAddressType.setDescription("This object specifies the type of Authentication Manager IP address, specified by cdstvAuthMgrAddress.")
_CdstvAuthMgrAddress_Type = InetAddress
_CdstvAuthMgrAddress_Object = MibScalar
cdstvAuthMgrAddress = _CdstvAuthMgrAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 751, 1, 2),
    _CdstvAuthMgrAddress_Type()
)
cdstvAuthMgrAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvAuthMgrAddress.setStatus("current")
if mibBuilder.loadTexts:
    cdstvAuthMgrAddress.setDescription("This object specifies the Authentication Manager IP address, typically the same as that of the master streamer, since the Authentication Manager resides on the master streamer. The type of the address is specified by cdstvAuthMgrAddressType.")


class _CdstvAuthMgrPort_Type(InetPortNumber):
    """Custom type cdstvAuthMgrPort based on InetPortNumber"""
    defaultValue = 7792


_CdstvAuthMgrPort_Type.__name__ = "InetPortNumber"
_CdstvAuthMgrPort_Object = MibScalar
cdstvAuthMgrPort = _CdstvAuthMgrPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 751, 1, 3),
    _CdstvAuthMgrPort_Type()
)
cdstvAuthMgrPort.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvAuthMgrPort.setStatus("current")
if mibBuilder.loadTexts:
    cdstvAuthMgrPort.setDescription("This object specifies the Authentication Manager port number.")
_CdstvAuthMgrEventIsAddressType_Type = InetAddressType
_CdstvAuthMgrEventIsAddressType_Object = MibScalar
cdstvAuthMgrEventIsAddressType = _CdstvAuthMgrEventIsAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 751, 1, 4),
    _CdstvAuthMgrEventIsAddressType_Type()
)
cdstvAuthMgrEventIsAddressType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvAuthMgrEventIsAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cdstvAuthMgrEventIsAddressType.setDescription("This object specifies the type of the IP address (specified by cdstvAuthMgrEventIsAddressType) of the EventIS server.")
_CdstvAuthMgrEventIsAddress_Type = InetAddress
_CdstvAuthMgrEventIsAddress_Object = MibScalar
cdstvAuthMgrEventIsAddress = _CdstvAuthMgrEventIsAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 751, 1, 5),
    _CdstvAuthMgrEventIsAddress_Type()
)
cdstvAuthMgrEventIsAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvAuthMgrEventIsAddress.setStatus("current")
if mibBuilder.loadTexts:
    cdstvAuthMgrEventIsAddress.setDescription("This object specifies the address or domain name of the EventIS server. The type of the address is specified by cdstvAuthMgrEventIsAddressType.")
_CdstvAuthMgrEventIsPort_Type = InetPortNumber
_CdstvAuthMgrEventIsPort_Object = MibScalar
cdstvAuthMgrEventIsPort = _CdstvAuthMgrEventIsPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 751, 1, 6),
    _CdstvAuthMgrEventIsPort_Type()
)
cdstvAuthMgrEventIsPort.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvAuthMgrEventIsPort.setStatus("current")
if mibBuilder.loadTexts:
    cdstvAuthMgrEventIsPort.setDescription("This object specifies the port number on the EventIS server used to receive authentication requests.")
_CdstvAuthMgrTraxisSoapInterface_Type = CiscoURLStringOrEmpty
_CdstvAuthMgrTraxisSoapInterface_Object = MibScalar
cdstvAuthMgrTraxisSoapInterface = _CdstvAuthMgrTraxisSoapInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 751, 1, 7),
    _CdstvAuthMgrTraxisSoapInterface_Type()
)
cdstvAuthMgrTraxisSoapInterface.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvAuthMgrTraxisSoapInterface.setStatus("current")
if mibBuilder.loadTexts:
    cdstvAuthMgrTraxisSoapInterface.setDescription("This object specifies the URL (including the address, port, and logical partition) on the Streamer used to receive messages about session tear-downs from TRAXIS.")


class _CdstvAuthMgrServerThreadPool_Type(Unsigned32):
    """Custom type cdstvAuthMgrServerThreadPool based on Unsigned32"""
    defaultValue = 5


_CdstvAuthMgrServerThreadPool_Type.__name__ = "Unsigned32"
_CdstvAuthMgrServerThreadPool_Object = MibScalar
cdstvAuthMgrServerThreadPool = _CdstvAuthMgrServerThreadPool_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 751, 1, 8),
    _CdstvAuthMgrServerThreadPool_Type()
)
cdstvAuthMgrServerThreadPool.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvAuthMgrServerThreadPool.setStatus("current")
if mibBuilder.loadTexts:
    cdstvAuthMgrServerThreadPool.setDescription("This object specifies the number of threads in the Authentication Manager server pool that are used to process authentication requests for the duration of the connection.")


class _CdstvAuthMgrDebugLevel_Type(Integer32):
    """Custom type cdstvAuthMgrDebugLevel based on Integer32"""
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


_CdstvAuthMgrDebugLevel_Type.__name__ = "Integer32"
_CdstvAuthMgrDebugLevel_Object = MibScalar
cdstvAuthMgrDebugLevel = _CdstvAuthMgrDebugLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 751, 1, 9),
    _CdstvAuthMgrDebugLevel_Type()
)
cdstvAuthMgrDebugLevel.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvAuthMgrDebugLevel.setStatus("current")
if mibBuilder.loadTexts:
    cdstvAuthMgrDebugLevel.setDescription("This object specifies the amount of debugging information logged. off(1) - Logging is disabled. low(2) - Errors and minimal information are logged. high(3) - Errors, warnings, and full information is logged.")
_CiscoCdstvAuthMgrMIBConform_ObjectIdentity = ObjectIdentity
ciscoCdstvAuthMgrMIBConform = _CiscoCdstvAuthMgrMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 751, 2)
)
_CiscoCdstvAuthMgrMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoCdstvAuthMgrMIBCompliances = _CiscoCdstvAuthMgrMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 751, 2, 1)
)
_CiscoCdstvAuthMgrMIBGroups_ObjectIdentity = ObjectIdentity
ciscoCdstvAuthMgrMIBGroups = _CiscoCdstvAuthMgrMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 751, 2, 2)
)

# Managed Objects groups

ciscoCdstvAuthMgrMIBMainObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 751, 2, 2, 1)
)
ciscoCdstvAuthMgrMIBMainObjectGroup.setObjects(
      *(("CISCO-CDSTV-AUTHMGR-MIB", "cdstvAuthMgrAddress"),
        ("CISCO-CDSTV-AUTHMGR-MIB", "cdstvAuthMgrPort"),
        ("CISCO-CDSTV-AUTHMGR-MIB", "cdstvAuthMgrEventIsPort"),
        ("CISCO-CDSTV-AUTHMGR-MIB", "cdstvAuthMgrTraxisSoapInterface"),
        ("CISCO-CDSTV-AUTHMGR-MIB", "cdstvAuthMgrServerThreadPool"),
        ("CISCO-CDSTV-AUTHMGR-MIB", "cdstvAuthMgrDebugLevel"),
        ("CISCO-CDSTV-AUTHMGR-MIB", "cdstvAuthMgrAddressType"),
        ("CISCO-CDSTV-AUTHMGR-MIB", "cdstvAuthMgrEventIsAddressType"),
        ("CISCO-CDSTV-AUTHMGR-MIB", "cdstvAuthMgrEventIsAddress"))
)
if mibBuilder.loadTexts:
    ciscoCdstvAuthMgrMIBMainObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCdstvAuthMgrMIBMainObjectGroup.setDescription("A collection of objects that provide status of authentication manager configuration.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoCdstvAuthMgrMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 751, 2, 1, 1)
)
ciscoCdstvAuthMgrMIBCompliance.setObjects(
    ("CISCO-CDSTV-AUTHMGR-MIB", "ciscoCdstvAuthMgrMIBMainObjectGroup")
)
if mibBuilder.loadTexts:
    ciscoCdstvAuthMgrMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCdstvAuthMgrMIBCompliance.setDescription("The compliance statement for the entities which implement the Cisco CDS TV Authentication Manager MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CDSTV-AUTHMGR-MIB",
    **{"ciscoCdstvAuthmgrMIB": ciscoCdstvAuthmgrMIB,
       "ciscoCdstvAuthMgrMIBNotifs": ciscoCdstvAuthMgrMIBNotifs,
       "ciscoCdstvAuthMgrMIBObjects": ciscoCdstvAuthMgrMIBObjects,
       "cdstvAuthMgrAddressType": cdstvAuthMgrAddressType,
       "cdstvAuthMgrAddress": cdstvAuthMgrAddress,
       "cdstvAuthMgrPort": cdstvAuthMgrPort,
       "cdstvAuthMgrEventIsAddressType": cdstvAuthMgrEventIsAddressType,
       "cdstvAuthMgrEventIsAddress": cdstvAuthMgrEventIsAddress,
       "cdstvAuthMgrEventIsPort": cdstvAuthMgrEventIsPort,
       "cdstvAuthMgrTraxisSoapInterface": cdstvAuthMgrTraxisSoapInterface,
       "cdstvAuthMgrServerThreadPool": cdstvAuthMgrServerThreadPool,
       "cdstvAuthMgrDebugLevel": cdstvAuthMgrDebugLevel,
       "ciscoCdstvAuthMgrMIBConform": ciscoCdstvAuthMgrMIBConform,
       "ciscoCdstvAuthMgrMIBCompliances": ciscoCdstvAuthMgrMIBCompliances,
       "ciscoCdstvAuthMgrMIBCompliance": ciscoCdstvAuthMgrMIBCompliance,
       "ciscoCdstvAuthMgrMIBGroups": ciscoCdstvAuthMgrMIBGroups,
       "ciscoCdstvAuthMgrMIBMainObjectGroup": ciscoCdstvAuthMgrMIBMainObjectGroup}
)
