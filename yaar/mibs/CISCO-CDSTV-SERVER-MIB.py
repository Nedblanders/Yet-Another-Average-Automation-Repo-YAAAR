# SNMP MIB module (CISCO-CDSTV-SERVER-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CDSTV-SERVER-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:09:41 2026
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

(Dscp,) = mibBuilder.importSymbols(
    "DIFFSERV-DSCP-TC",
    "Dscp")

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

ciscoCdstvServerMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 754)
)
if mibBuilder.loadTexts:
    ciscoCdstvServerMIB.setRevisions(
        ("2012-12-12 00:00",
         "2010-07-13 00:00")
    )
if mibBuilder.loadTexts:
    ciscoCdstvServerMIB.setLastUpdated("201212120000Z")
if mibBuilder.loadTexts:
    ciscoCdstvServerMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoCdstvServerMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-cds@cisco.com")
if mibBuilder.loadTexts:
    ciscoCdstvServerMIB.setDescription("This MIB module defines server configuration that faciliate the management of the Cisco Content Delivery System for TV (CDS-TV) product family. CDS-TV is a suite of products and software applications providing ingest, storage, caching, streaming, playout and on-demand delivery of video to television or set-top-box clients. Abbreviations: CDS Content Delivery System CDSM Content Delivery System Manager ISA Interactive Services Architecture ISV Integrated Streamer-Vault FSI File Service Interface FTP File Transfer Protocol MPEG Motion Picture Experts Group MSA Managed Services Architecture NDVR Network Digital Video Recorder RTSP Real-Time Streaming Protocol STB Set-Top Box VVI Virtual Video Infrastructure Device Roles: Vault: Content delivery application responsible for ingesting and storing video content and making it available to streamers and/or caching nodes. Caching Nodes: Content delivery application responsible for caching content from vault (using CCP) and then streaming content out to streamers over HTTP or CCP. Streamer: Content delivery application responsible for streaming video out to STB's. ISV: Content delivery application capable of acting as both a vault and as a streamer in a single device. Controller (also called 'CDSM'): CDS application providing a web-based interface for monitoring, control and configuration of CDS devices(streamers, vaults, caching nodes and ISV's), device arrays/groups, and the complete CDS deployment. Recorder: Content delivery application responsible for recording NDVR content and delivering it to streamers. Role-specific objects: cdstvServerCommonObjects apply to all roles cdstvServerStreamingObjects apply to streamer and ISV role specified by cdstvServerRole cdstvServerStorageObjects apply to vault and ISV role specified by cdstvServerRole cdstvServerCachingObjects apply to cachingserver role specified by cdstvServerRole")


# Types definitions


# TEXTUAL-CONVENTIONS



class CiscoCdstvEcn(TextualConvention, Integer32):
    status = "current"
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
        *(("ect1", 1),
          ("ect0", 2),
          ("congestion", 3),
          ("disabled", 4))
    )

    if mibBuilder.loadTexts:
        description = "The Explicit Congestion Notification (ECN) field consists of two bits that denote the end points of a transfer protocol as ECN-capable, or that ECN is not being used. The possible values of the ECN Capable Transport Codepoint (ECT) are: ect1(1) - Use ECN with ECT(1) setting. ect0(2) - Use ECN with ECT(0) setting (recommended). congestion(3) - Congestion is experienced by router. disabled(4) - Do not use ECN Setting the ECN field to 3 is performed by the router to indicate congestion is experienced. ECN is set separately for cache and transport interfaces. ECN can also be set for HTTP Streamers when HTTP is selected as the cache-fill protocol for VVI."


# MIB Managed Objects in the order of their OIDs

_CiscoCdstvServerMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoCdstvServerMIBNotifs = _CiscoCdstvServerMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 754, 0)
)
_CiscoCdstvServerMIBObjects_ObjectIdentity = ObjectIdentity
ciscoCdstvServerMIBObjects = _CiscoCdstvServerMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 754, 1)
)
_CdstvServerCommonObjects_ObjectIdentity = ObjectIdentity
cdstvServerCommonObjects = _CdstvServerCommonObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 754, 1, 1)
)


class _CdstvServerRole_Type(Integer32):
    """Custom type cdstvServerRole based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("isv", 1),
          ("vault", 2),
          ("streamer", 3),
          ("controller", 4),
          ("cachingserver", 5),
          ("recorder", 6))
    )


_CdstvServerRole_Type.__name__ = "Integer32"
_CdstvServerRole_Object = MibScalar
cdstvServerRole = _CdstvServerRole_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 754, 1, 1, 1),
    _CdstvServerRole_Type()
)
cdstvServerRole.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdstvServerRole.setStatus("current")
if mibBuilder.loadTexts:
    cdstvServerRole.setDescription("This object indicates the type/role of this server: isv(1) - Cisco CDS Integrated Streamer Vault vault(2) - Cisco CDS Vault streamer(3) - Cisco CDS Streamer controller(4) - Cisco CDS Manager (CDSM) cachingserver(5) - Cisco CDS Caching Node/Server recorder(6) - Cisco CDS Recorder")
_CdstvServerPartNo_Type = SnmpAdminString
_CdstvServerPartNo_Object = MibScalar
cdstvServerPartNo = _CdstvServerPartNo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 754, 1, 1, 2),
    _CdstvServerPartNo_Type()
)
cdstvServerPartNo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdstvServerPartNo.setStatus("current")
if mibBuilder.loadTexts:
    cdstvServerPartNo.setDescription("This object indicates the part number of this device, which uniquely identifies the type of hardware this CDS application is running on, for example, CDE-420 2S3.")
_CdstvServerID_Type = Unsigned32
_CdstvServerID_Object = MibScalar
cdstvServerID = _CdstvServerID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 754, 1, 1, 3),
    _CdstvServerID_Type()
)
cdstvServerID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdstvServerID.setStatus("current")
if mibBuilder.loadTexts:
    cdstvServerID.setDescription("This object indicates the unique server ID assigned to this device. Server ID's are auto-assigned by the CDS when servers are configured and are used to uniquely identify, optionally with the group ID, a device in the CDS.")
_CdstvServerGroupID_Type = Unsigned32
_CdstvServerGroupID_Object = MibScalar
cdstvServerGroupID = _CdstvServerGroupID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 754, 1, 1, 4),
    _CdstvServerGroupID_Type()
)
cdstvServerGroupID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdstvServerGroupID.setStatus("current")
if mibBuilder.loadTexts:
    cdstvServerGroupID.setDescription("This object indicates the group ID of the group this server belong to. Group ID's are auto-assigned when server groups are configured in the CDS.")


class _CdstvServerHostname_Type(SnmpAdminString):
    """Custom type cdstvServerHostname based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CdstvServerHostname_Type.__name__ = "SnmpAdminString"
_CdstvServerHostname_Object = MibScalar
cdstvServerHostname = _CdstvServerHostname_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 754, 1, 1, 5),
    _CdstvServerHostname_Type()
)
cdstvServerHostname.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvServerHostname.setStatus("current")
if mibBuilder.loadTexts:
    cdstvServerHostname.setDescription("This object specifies the optional fully qualified hostname for this server, for example, vault.cisco.com.")


class _CdstvServerTTL_Type(Unsigned32):
    """Custom type cdstvServerTTL based on Unsigned32"""
    defaultValue = 16

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CdstvServerTTL_Type.__name__ = "Unsigned32"
_CdstvServerTTL_Object = MibScalar
cdstvServerTTL = _CdstvServerTTL_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 754, 1, 1, 6),
    _CdstvServerTTL_Type()
)
cdstvServerTTL.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvServerTTL.setStatus("current")
if mibBuilder.loadTexts:
    cdstvServerTTL.setUnits("hops")
if mibBuilder.loadTexts:
    cdstvServerTTL.setDescription("This object specifies the IP time to live (TTL) for data packets.")
_CdstvServerDefaultStreamCacheSettings_ObjectIdentity = ObjectIdentity
cdstvServerDefaultStreamCacheSettings = _CdstvServerDefaultStreamCacheSettings_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 754, 1, 1, 7)
)


class _CdstvServerSourceAddressType_Type(InetAddressType):
    """Custom type cdstvServerSourceAddressType based on InetAddressType"""
    defaultValue = 1


_CdstvServerSourceAddressType_Type.__name__ = "InetAddressType"
_CdstvServerSourceAddressType_Object = MibScalar
cdstvServerSourceAddressType = _CdstvServerSourceAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 754, 1, 1, 7, 1),
    _CdstvServerSourceAddressType_Type()
)
cdstvServerSourceAddressType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvServerSourceAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cdstvServerSourceAddressType.setDescription("This object specifies the type of the default source IP address (specified by the cdstvServerSourceAddress) for all stream and cache interfaces.")


class _CdstvServerSourceAddress_Type(InetAddress):
    """Custom type cdstvServerSourceAddress based on InetAddress"""
    defaultValue = OctetString("192.168.207.65")


_CdstvServerSourceAddress_Type.__name__ = "InetAddress"
_CdstvServerSourceAddress_Object = MibScalar
cdstvServerSourceAddress = _CdstvServerSourceAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 754, 1, 1, 7, 2),
    _CdstvServerSourceAddress_Type()
)
cdstvServerSourceAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvServerSourceAddress.setStatus("current")
if mibBuilder.loadTexts:
    cdstvServerSourceAddress.setDescription("This object specifies the default source IP address for all stream and cache interfaces. The type of this address is specified by the cdstvServerSourceAddressType.")


class _CdstvServerCachePort_Type(InetPortNumber):
    """Custom type cdstvServerCachePort based on InetPortNumber"""
    defaultValue = 48879


_CdstvServerCachePort_Type.__name__ = "InetPortNumber"
_CdstvServerCachePort_Object = MibScalar
cdstvServerCachePort = _CdstvServerCachePort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 754, 1, 1, 7, 3),
    _CdstvServerCachePort_Type()
)
cdstvServerCachePort.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvServerCachePort.setStatus("current")
if mibBuilder.loadTexts:
    cdstvServerCachePort.setDescription("This object specifies the default UDP port number used for cache traffic between servers.")
_CdstvCacheJumboFramesEnable_Type = TruthValue
_CdstvCacheJumboFramesEnable_Object = MibScalar
cdstvCacheJumboFramesEnable = _CdstvCacheJumboFramesEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 754, 1, 1, 8),
    _CdstvCacheJumboFramesEnable_Type()
)
cdstvCacheJumboFramesEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvCacheJumboFramesEnable.setStatus("current")
if mibBuilder.loadTexts:
    cdstvCacheJumboFramesEnable.setDescription("This object specifies the status of jumbo frames on cache interfaces: 'true' - Jumbo frames are enabled 'false' - Jumbo frames are disabled")
_CdstvServerOffloadEnable_Type = TruthValue
_CdstvServerOffloadEnable_Object = MibScalar
cdstvServerOffloadEnable = _CdstvServerOffloadEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 754, 1, 1, 9),
    _CdstvServerOffloadEnable_Type()
)
cdstvServerOffloadEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvServerOffloadEnable.setStatus("current")
if mibBuilder.loadTexts:
    cdstvServerOffloadEnable.setDescription("This object specifies the current offload status of the server. When Server Offload is enabled, the server is configured not to accept new provisioning. 'true' - Server offload is enabled 'false' - Server offload is disabled")
_CdstvServerTransportCacheIPPkts_ObjectIdentity = ObjectIdentity
cdstvServerTransportCacheIPPkts = _CdstvServerTransportCacheIPPkts_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 754, 1, 1, 10)
)
_CdstvServerTransportDSCP_Type = Dscp
_CdstvServerTransportDSCP_Object = MibScalar
cdstvServerTransportDSCP = _CdstvServerTransportDSCP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 754, 1, 1, 10, 1),
    _CdstvServerTransportDSCP_Type()
)
cdstvServerTransportDSCP.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvServerTransportDSCP.setStatus("current")
if mibBuilder.loadTexts:
    cdstvServerTransportDSCP.setDescription("This object specifies the Differentiated Services Code Point (DSCP) for the Transport Interface on this server. DSCP uses six bits of the DiffServ field, which was originally the ToS octet, to mark all outgoing packets with a specific DSCP value. Cache or transport traffic may require certain forwarding behavior, known as the per-hop behavior (PHB), which is specified in the DSCP. The network gives priority to marked traffic. Generally, the lower number has lower priority and the higher number has higher priority. DSCP is set separately for cache and transport interfaces. DSCP can also be set for HTTP Streamers when HTTP is selected as the cache-fill protocol for VVI.")
_CdstvServerTransportECN_Type = CiscoCdstvEcn
_CdstvServerTransportECN_Object = MibScalar
cdstvServerTransportECN = _CdstvServerTransportECN_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 754, 1, 1, 10, 2),
    _CdstvServerTransportECN_Type()
)
cdstvServerTransportECN.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvServerTransportECN.setStatus("current")
if mibBuilder.loadTexts:
    cdstvServerTransportECN.setDescription("This object specifies the Explicit Congestion Notification (ECN) for the Transport Interface on this server.")
_CdstvServerCacheDSCP_Type = Dscp
_CdstvServerCacheDSCP_Object = MibScalar
cdstvServerCacheDSCP = _CdstvServerCacheDSCP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 754, 1, 1, 10, 3),
    _CdstvServerCacheDSCP_Type()
)
cdstvServerCacheDSCP.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvServerCacheDSCP.setStatus("current")
if mibBuilder.loadTexts:
    cdstvServerCacheDSCP.setDescription("his object specifies the Differentiated Services Code Point (DSCP) for the Cache Interface on this server. DSCP uses six bits of the DiffServ field, which was originally the ToS octet, to mark all outgoing packets with a specific DSCP value. Cache or transport traffic may require certain forwarding behavior, known as the per-hop behavior (PHB), which is specified in the DSCP. The network gives priority to marked traffic. Generally, the lower number has lower priority and the higher number has higher priority. DSCP is set separately for cache and transport interfaces. DSCP can also be set for HTTP Streamers when HTTP is selected as the cache-fill protocol for VVI.")
_CdstvServerCacheECN_Type = CiscoCdstvEcn
_CdstvServerCacheECN_Object = MibScalar
cdstvServerCacheECN = _CdstvServerCacheECN_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 754, 1, 1, 10, 4),
    _CdstvServerCacheECN_Type()
)
cdstvServerCacheECN.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvServerCacheECN.setStatus("current")
if mibBuilder.loadTexts:
    cdstvServerCacheECN.setDescription("This object specifies the Explicit Congestion Notification (ECN) for the Cache Interface on this server.")
_CdstvServerNullStreamingEnable_Type = TruthValue
_CdstvServerNullStreamingEnable_Object = MibScalar
cdstvServerNullStreamingEnable = _CdstvServerNullStreamingEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 754, 1, 1, 11),
    _CdstvServerNullStreamingEnable_Type()
)
cdstvServerNullStreamingEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvServerNullStreamingEnable.setStatus("current")
if mibBuilder.loadTexts:
    cdstvServerNullStreamingEnable.setDescription("This object specifies whether the streaming of null MPEG files is allowed or not: 'true' - Null MPEG streaming is allowed. 'false' - NUll MPEG streaming is not allowed.")
_CdstvServerStreamingObjects_ObjectIdentity = ObjectIdentity
cdstvServerStreamingObjects = _CdstvServerStreamingObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 754, 1, 2)
)


class _CdstvServerStartingTransportPort_Type(InetPortNumber):
    """Custom type cdstvServerStartingTransportPort based on InetPortNumber"""
    defaultValue = 48879


_CdstvServerStartingTransportPort_Type.__name__ = "InetPortNumber"
_CdstvServerStartingTransportPort_Object = MibScalar
cdstvServerStartingTransportPort = _CdstvServerStartingTransportPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 754, 1, 2, 1),
    _CdstvServerStartingTransportPort_Type()
)
cdstvServerStartingTransportPort.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvServerStartingTransportPort.setStatus("current")
if mibBuilder.loadTexts:
    cdstvServerStartingTransportPort.setDescription("This object specifies the beginning default UDP port number used for stream and stream/cache interfaces on this streamer or ISV.")
_CdstvServerEndingTransportPort_Type = InetPortNumber
_CdstvServerEndingTransportPort_Object = MibScalar
cdstvServerEndingTransportPort = _CdstvServerEndingTransportPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 754, 1, 2, 2),
    _CdstvServerEndingTransportPort_Type()
)
cdstvServerEndingTransportPort.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvServerEndingTransportPort.setStatus("current")
if mibBuilder.loadTexts:
    cdstvServerEndingTransportPort.setDescription("This object specifies the ending default UDP port number used for stream and stream/cache interfaces on this streamer or ISV.")
_CdstvStreamJumboFramesEnable_Type = TruthValue
_CdstvStreamJumboFramesEnable_Object = MibScalar
cdstvStreamJumboFramesEnable = _CdstvStreamJumboFramesEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 754, 1, 2, 3),
    _CdstvStreamJumboFramesEnable_Type()
)
cdstvStreamJumboFramesEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvStreamJumboFramesEnable.setStatus("current")
if mibBuilder.loadTexts:
    cdstvStreamJumboFramesEnable.setDescription("This object specifies the status of jumbo frames on stream interfaces of this streamer or ISV: 'true' - Jumbo frames are enabled. 'false' - Jumbo frames are disabled.")
_CdstvServerStreamGroupInfo_ObjectIdentity = ObjectIdentity
cdstvServerStreamGroupInfo = _CdstvServerStreamGroupInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 754, 1, 2, 4)
)
_CdstvServerStreamGroupName_Type = SnmpAdminString
_CdstvServerStreamGroupName_Object = MibScalar
cdstvServerStreamGroupName = _CdstvServerStreamGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 754, 1, 2, 4, 1),
    _CdstvServerStreamGroupName_Type()
)
cdstvServerStreamGroupName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdstvServerStreamGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cdstvServerStreamGroupName.setDescription("This object indicates the name of the stream group this streamer or ISV is a member of. Group name for a stream group is configured in the CDSM.")
_CdstvServerStreamGroupID_Type = Unsigned32
_CdstvServerStreamGroupID_Object = MibScalar
cdstvServerStreamGroupID = _CdstvServerStreamGroupID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 754, 1, 2, 4, 2),
    _CdstvServerStreamGroupID_Type()
)
cdstvServerStreamGroupID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdstvServerStreamGroupID.setStatus("current")
if mibBuilder.loadTexts:
    cdstvServerStreamGroupID.setDescription("This object indicates the ID of the stream group this streamer or ISV is a member of. Stream group ID is auto-assigned by CDS when the stream group is created.")
_CdstvServerStreamerIsCache_Type = TruthValue
_CdstvServerStreamerIsCache_Object = MibScalar
cdstvServerStreamerIsCache = _CdstvServerStreamerIsCache_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 754, 1, 2, 4, 3),
    _CdstvServerStreamerIsCache_Type()
)
cdstvServerStreamerIsCache.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvServerStreamerIsCache.setStatus("current")
if mibBuilder.loadTexts:
    cdstvServerStreamerIsCache.setDescription("This object specifies whether 'Streamer Is Cache' is enabled on this streamer. If 'Streamer Is Cache' is enabled, the Streamer can be used as a possible cache-fill source by a Streamer in a different Stream Group. All Stream Groups that have at least one Streamer with 'Streamer is Cache' enabled are displayed on the 'Stream to Cache Map' page, where the Stream Group can be selected as a possible cache-fill source and given a preference. Only the Streamers with 'Streamer Is Cache' enabled are used as possible cache-fill sources. The protocol used for cache-fill responses from Streamers is always CCP. 'true' - 'Streamer Is Cache' is enabled 'false' - 'Streamer Is Cache' is disabled")
_CdstvServerStorageObjects_ObjectIdentity = ObjectIdentity
cdstvServerStorageObjects = _CdstvServerStorageObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 754, 1, 3)
)


class _CdstvVaultMirrorCopies_Type(Unsigned32):
    """Custom type cdstvVaultMirrorCopies based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 10),
    )


_CdstvVaultMirrorCopies_Type.__name__ = "Unsigned32"
_CdstvVaultMirrorCopies_Object = MibScalar
cdstvVaultMirrorCopies = _CdstvVaultMirrorCopies_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 754, 1, 3, 1),
    _CdstvVaultMirrorCopies_Type()
)
cdstvVaultMirrorCopies.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvVaultMirrorCopies.setStatus("current")
if mibBuilder.loadTexts:
    cdstvVaultMirrorCopies.setUnits("copies")
if mibBuilder.loadTexts:
    cdstvVaultMirrorCopies.setDescription("This object specifies the number of content copies on a Vault or ISV that will ensure there is at least one copy at each site.")


class _CdstvVaultLocalCopies_Type(Unsigned32):
    """Custom type cdstvVaultLocalCopies based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4),
    )


_CdstvVaultLocalCopies_Type.__name__ = "Unsigned32"
_CdstvVaultLocalCopies_Object = MibScalar
cdstvVaultLocalCopies = _CdstvVaultLocalCopies_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 754, 1, 3, 2),
    _CdstvVaultLocalCopies_Type()
)
cdstvVaultLocalCopies.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvVaultLocalCopies.setStatus("current")
if mibBuilder.loadTexts:
    cdstvVaultLocalCopies.setUnits("copies")
if mibBuilder.loadTexts:
    cdstvVaultLocalCopies.setDescription("This object specifies the number of local copies on a Vaults or ISV at a site.")
_CdstvServerFTPOutSettings_ObjectIdentity = ObjectIdentity
cdstvServerFTPOutSettings = _CdstvServerFTPOutSettings_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 754, 1, 3, 3)
)


class _CdstvServerFTPOutInterface_Type(Integer32):
    """Custom type cdstvServerFTPOutInterface based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("management", 1),
          ("ingest", 2))
    )


_CdstvServerFTPOutInterface_Type.__name__ = "Integer32"
_CdstvServerFTPOutInterface_Object = MibScalar
cdstvServerFTPOutInterface = _CdstvServerFTPOutInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 754, 1, 3, 3, 1),
    _CdstvServerFTPOutInterface_Type()
)
cdstvServerFTPOutInterface.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvServerFTPOutInterface.setStatus("current")
if mibBuilder.loadTexts:
    cdstvServerFTPOutInterface.setDescription("This object specifies whether the management interface or the ingest interface is used for FTP pull and FTP push on a Vault or ISV. management(1) - Management interface is used for FTP pull and FTP push ingest(2) - Ingest interface is used for FTP pull and FTP push")


class _CdstvServerFTPOutBandwidth_Type(Unsigned32):
    """Custom type cdstvServerFTPOutBandwidth based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1000),
    )


_CdstvServerFTPOutBandwidth_Type.__name__ = "Unsigned32"
_CdstvServerFTPOutBandwidth_Object = MibScalar
cdstvServerFTPOutBandwidth = _CdstvServerFTPOutBandwidth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 754, 1, 3, 3, 2),
    _CdstvServerFTPOutBandwidth_Type()
)
cdstvServerFTPOutBandwidth.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvServerFTPOutBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    cdstvServerFTPOutBandwidth.setUnits("Mbps")
if mibBuilder.loadTexts:
    cdstvServerFTPOutBandwidth.setDescription("This object specifies the maximum bandwidth allowed for FTP functionality on a Vault or ISV.")


class _CdstvServerFTPOutSessions_Type(Unsigned32):
    """Custom type cdstvServerFTPOutSessions based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CdstvServerFTPOutSessions_Type.__name__ = "Unsigned32"
_CdstvServerFTPOutSessions_Object = MibScalar
cdstvServerFTPOutSessions = _CdstvServerFTPOutSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 754, 1, 3, 3, 3),
    _CdstvServerFTPOutSessions_Type()
)
cdstvServerFTPOutSessions.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvServerFTPOutSessions.setStatus("current")
if mibBuilder.loadTexts:
    cdstvServerFTPOutSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    cdstvServerFTPOutSessions.setDescription("This object specifies the maximum number of FTP out sessions allowed on a Vault or ISV.")
_CdstvServerVaultGroupInformation_ObjectIdentity = ObjectIdentity
cdstvServerVaultGroupInformation = _CdstvServerVaultGroupInformation_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 754, 1, 3, 4)
)
_CdstvServerVaultGroupName_Type = SnmpAdminString
_CdstvServerVaultGroupName_Object = MibScalar
cdstvServerVaultGroupName = _CdstvServerVaultGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 754, 1, 3, 4, 1),
    _CdstvServerVaultGroupName_Type()
)
cdstvServerVaultGroupName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdstvServerVaultGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cdstvServerVaultGroupName.setDescription("This object indicates the name of the vault group this Vault is a member of. Group name for a vault group is configured in the CDSM.")
_CdstvServerVaultGroupID_Type = Unsigned32
_CdstvServerVaultGroupID_Object = MibScalar
cdstvServerVaultGroupID = _CdstvServerVaultGroupID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 754, 1, 3, 4, 2),
    _CdstvServerVaultGroupID_Type()
)
cdstvServerVaultGroupID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdstvServerVaultGroupID.setStatus("current")
if mibBuilder.loadTexts:
    cdstvServerVaultGroupID.setDescription("This object indicates the ID of the vault group this Vault is a member of. Vault Group ID is auto-assigned by the CDS when a vault group is configured.")
_CdstvServerCachingObjects_ObjectIdentity = ObjectIdentity
cdstvServerCachingObjects = _CdstvServerCachingObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 754, 1, 4)
)
_CdstvServerCacheGroupInformation_ObjectIdentity = ObjectIdentity
cdstvServerCacheGroupInformation = _CdstvServerCacheGroupInformation_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 754, 1, 4, 1)
)
_CdstvServerCacheGroupName_Type = SnmpAdminString
_CdstvServerCacheGroupName_Object = MibScalar
cdstvServerCacheGroupName = _CdstvServerCacheGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 754, 1, 4, 1, 1),
    _CdstvServerCacheGroupName_Type()
)
cdstvServerCacheGroupName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdstvServerCacheGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cdstvServerCacheGroupName.setDescription("This object indicates the name of the cache group this Caching Node is a member of. Group name for a caching group is configured in the CDSM.")
_CdstvServerCacheGroupID_Type = Unsigned32
_CdstvServerCacheGroupID_Object = MibScalar
cdstvServerCacheGroupID = _CdstvServerCacheGroupID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 754, 1, 4, 1, 2),
    _CdstvServerCacheGroupID_Type()
)
cdstvServerCacheGroupID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdstvServerCacheGroupID.setStatus("current")
if mibBuilder.loadTexts:
    cdstvServerCacheGroupID.setDescription("This object indicates the ID of the caching group this Caching Node is a member of. Caching Group ID is auto-assigned by the CDS when a caching group is created.")
_CiscoCdstvServerMIBConform_ObjectIdentity = ObjectIdentity
ciscoCdstvServerMIBConform = _CiscoCdstvServerMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 754, 2)
)
_CiscoCdstvServerMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoCdstvServerMIBCompliances = _CiscoCdstvServerMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 754, 2, 1)
)
_CiscoCdstvServerMIBGroups_ObjectIdentity = ObjectIdentity
ciscoCdstvServerMIBGroups = _CiscoCdstvServerMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 754, 2, 2)
)

# Managed Objects groups

ciscoCdstvServerMIBMainObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 754, 2, 2, 1)
)
ciscoCdstvServerMIBMainObjectGroup.setObjects(
      *(("CISCO-CDSTV-SERVER-MIB", "cdstvServerRole"),
        ("CISCO-CDSTV-SERVER-MIB", "cdstvServerPartNo"),
        ("CISCO-CDSTV-SERVER-MIB", "cdstvServerID"),
        ("CISCO-CDSTV-SERVER-MIB", "cdstvServerGroupID"),
        ("CISCO-CDSTV-SERVER-MIB", "cdstvServerHostname"),
        ("CISCO-CDSTV-SERVER-MIB", "cdstvServerTTL"),
        ("CISCO-CDSTV-SERVER-MIB", "cdstvServerSourceAddress"),
        ("CISCO-CDSTV-SERVER-MIB", "cdstvServerCachePort"),
        ("CISCO-CDSTV-SERVER-MIB", "cdstvCacheJumboFramesEnable"),
        ("CISCO-CDSTV-SERVER-MIB", "cdstvServerOffloadEnable"),
        ("CISCO-CDSTV-SERVER-MIB", "cdstvServerTransportDSCP"),
        ("CISCO-CDSTV-SERVER-MIB", "cdstvServerTransportECN"),
        ("CISCO-CDSTV-SERVER-MIB", "cdstvServerCacheDSCP"),
        ("CISCO-CDSTV-SERVER-MIB", "cdstvServerCacheECN"),
        ("CISCO-CDSTV-SERVER-MIB", "cdstvServerSourceAddressType"),
        ("CISCO-CDSTV-SERVER-MIB", "cdstvServerNullStreamingEnable"))
)
if mibBuilder.loadTexts:
    ciscoCdstvServerMIBMainObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCdstvServerMIBMainObjectGroup.setDescription("A collection of common objects that provide CDS-TV server configuration for all device roles.")

ciscoCdstvServerMIBStreamingObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 754, 2, 2, 2)
)
ciscoCdstvServerMIBStreamingObjectGroup.setObjects(
      *(("CISCO-CDSTV-SERVER-MIB", "cdstvServerStartingTransportPort"),
        ("CISCO-CDSTV-SERVER-MIB", "cdstvServerEndingTransportPort"),
        ("CISCO-CDSTV-SERVER-MIB", "cdstvStreamJumboFramesEnable"),
        ("CISCO-CDSTV-SERVER-MIB", "cdstvServerStreamGroupName"),
        ("CISCO-CDSTV-SERVER-MIB", "cdstvServerStreamGroupID"),
        ("CISCO-CDSTV-SERVER-MIB", "cdstvServerStreamerIsCache"))
)
if mibBuilder.loadTexts:
    ciscoCdstvServerMIBStreamingObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCdstvServerMIBStreamingObjectGroup.setDescription("A collection of streaming objects that provide CDS-TV server configuration for all streamers and ISVs.")

ciscoCdstvServerMIBStorageObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 754, 2, 2, 3)
)
ciscoCdstvServerMIBStorageObjectGroup.setObjects(
      *(("CISCO-CDSTV-SERVER-MIB", "cdstvVaultMirrorCopies"),
        ("CISCO-CDSTV-SERVER-MIB", "cdstvVaultLocalCopies"),
        ("CISCO-CDSTV-SERVER-MIB", "cdstvServerFTPOutInterface"),
        ("CISCO-CDSTV-SERVER-MIB", "cdstvServerFTPOutBandwidth"),
        ("CISCO-CDSTV-SERVER-MIB", "cdstvServerFTPOutSessions"),
        ("CISCO-CDSTV-SERVER-MIB", "cdstvServerVaultGroupName"),
        ("CISCO-CDSTV-SERVER-MIB", "cdstvServerVaultGroupID"))
)
if mibBuilder.loadTexts:
    ciscoCdstvServerMIBStorageObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCdstvServerMIBStorageObjectGroup.setDescription("A collection of storage objects that provide CDS-TV server configuration for vaults.")

ciscoCdstvServerMIBCachingObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 754, 2, 2, 4)
)
ciscoCdstvServerMIBCachingObjectGroup.setObjects(
      *(("CISCO-CDSTV-SERVER-MIB", "cdstvServerCacheGroupName"),
        ("CISCO-CDSTV-SERVER-MIB", "cdstvServerCacheGroupID"))
)
if mibBuilder.loadTexts:
    ciscoCdstvServerMIBCachingObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCdstvServerMIBCachingObjectGroup.setDescription("A collection of caching objects that provide CDS-TV server configuration for Caching Nodes.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoCdstvServerMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 754, 2, 1, 1)
)
ciscoCdstvServerMIBCompliance.setObjects(
      *(("CISCO-CDSTV-SERVER-MIB", "ciscoCdstvServerMIBMainObjectGroup"),
        ("CISCO-CDSTV-SERVER-MIB", "ciscoCdstvServerMIBStreamingObjectGroup"),
        ("CISCO-CDSTV-SERVER-MIB", "ciscoCdstvServerMIBStorageObjectGroup"),
        ("CISCO-CDSTV-SERVER-MIB", "ciscoCdstvServerMIBCachingObjectGroup"))
)
if mibBuilder.loadTexts:
    ciscoCdstvServerMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCdstvServerMIBCompliance.setDescription("The compliance statement for the entities which implement the Cisco CDS TV Server setup MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CDSTV-SERVER-MIB",
    **{"CiscoCdstvEcn": CiscoCdstvEcn,
       "ciscoCdstvServerMIB": ciscoCdstvServerMIB,
       "ciscoCdstvServerMIBNotifs": ciscoCdstvServerMIBNotifs,
       "ciscoCdstvServerMIBObjects": ciscoCdstvServerMIBObjects,
       "cdstvServerCommonObjects": cdstvServerCommonObjects,
       "cdstvServerRole": cdstvServerRole,
       "cdstvServerPartNo": cdstvServerPartNo,
       "cdstvServerID": cdstvServerID,
       "cdstvServerGroupID": cdstvServerGroupID,
       "cdstvServerHostname": cdstvServerHostname,
       "cdstvServerTTL": cdstvServerTTL,
       "cdstvServerDefaultStreamCacheSettings": cdstvServerDefaultStreamCacheSettings,
       "cdstvServerSourceAddressType": cdstvServerSourceAddressType,
       "cdstvServerSourceAddress": cdstvServerSourceAddress,
       "cdstvServerCachePort": cdstvServerCachePort,
       "cdstvCacheJumboFramesEnable": cdstvCacheJumboFramesEnable,
       "cdstvServerOffloadEnable": cdstvServerOffloadEnable,
       "cdstvServerTransportCacheIPPkts": cdstvServerTransportCacheIPPkts,
       "cdstvServerTransportDSCP": cdstvServerTransportDSCP,
       "cdstvServerTransportECN": cdstvServerTransportECN,
       "cdstvServerCacheDSCP": cdstvServerCacheDSCP,
       "cdstvServerCacheECN": cdstvServerCacheECN,
       "cdstvServerNullStreamingEnable": cdstvServerNullStreamingEnable,
       "cdstvServerStreamingObjects": cdstvServerStreamingObjects,
       "cdstvServerStartingTransportPort": cdstvServerStartingTransportPort,
       "cdstvServerEndingTransportPort": cdstvServerEndingTransportPort,
       "cdstvStreamJumboFramesEnable": cdstvStreamJumboFramesEnable,
       "cdstvServerStreamGroupInfo": cdstvServerStreamGroupInfo,
       "cdstvServerStreamGroupName": cdstvServerStreamGroupName,
       "cdstvServerStreamGroupID": cdstvServerStreamGroupID,
       "cdstvServerStreamerIsCache": cdstvServerStreamerIsCache,
       "cdstvServerStorageObjects": cdstvServerStorageObjects,
       "cdstvVaultMirrorCopies": cdstvVaultMirrorCopies,
       "cdstvVaultLocalCopies": cdstvVaultLocalCopies,
       "cdstvServerFTPOutSettings": cdstvServerFTPOutSettings,
       "cdstvServerFTPOutInterface": cdstvServerFTPOutInterface,
       "cdstvServerFTPOutBandwidth": cdstvServerFTPOutBandwidth,
       "cdstvServerFTPOutSessions": cdstvServerFTPOutSessions,
       "cdstvServerVaultGroupInformation": cdstvServerVaultGroupInformation,
       "cdstvServerVaultGroupName": cdstvServerVaultGroupName,
       "cdstvServerVaultGroupID": cdstvServerVaultGroupID,
       "cdstvServerCachingObjects": cdstvServerCachingObjects,
       "cdstvServerCacheGroupInformation": cdstvServerCacheGroupInformation,
       "cdstvServerCacheGroupName": cdstvServerCacheGroupName,
       "cdstvServerCacheGroupID": cdstvServerCacheGroupID,
       "ciscoCdstvServerMIBConform": ciscoCdstvServerMIBConform,
       "ciscoCdstvServerMIBCompliances": ciscoCdstvServerMIBCompliances,
       "ciscoCdstvServerMIBCompliance": ciscoCdstvServerMIBCompliance,
       "ciscoCdstvServerMIBGroups": ciscoCdstvServerMIBGroups,
       "ciscoCdstvServerMIBMainObjectGroup": ciscoCdstvServerMIBMainObjectGroup,
       "ciscoCdstvServerMIBStreamingObjectGroup": ciscoCdstvServerMIBStreamingObjectGroup,
       "ciscoCdstvServerMIBStorageObjectGroup": ciscoCdstvServerMIBStorageObjectGroup,
       "ciscoCdstvServerMIBCachingObjectGroup": ciscoCdstvServerMIBCachingObjectGroup}
)
