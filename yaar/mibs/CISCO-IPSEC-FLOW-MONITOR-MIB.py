# SNMP MIB module (CISCO-IPSEC-FLOW-MONITOR-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IPSEC-FLOW-MONITOR-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:37:32 2026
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

(cmgwIndex,) = mibBuilder.importSymbols(
    "CISCO-MEDIA-GATEWAY-MIB",
    "cmgwIndex")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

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
 TimeInterval,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeInterval",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoIpSecFlowMonitorMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 171)
)
if mibBuilder.loadTexts:
    ciscoIpSecFlowMonitorMIB.setRevisions(
        ("2007-10-24 00:00",
         "2004-10-12 00:00",
         "2000-10-13 18:00",
         "2000-08-17 12:59")
    )
if mibBuilder.loadTexts:
    ciscoIpSecFlowMonitorMIB.setLastUpdated("200710240000Z")
if mibBuilder.loadTexts:
    ciscoIpSecFlowMonitorMIB.setOrganization("Tivoli Systems and Cisco Systems")
if mibBuilder.loadTexts:
    ciscoIpSecFlowMonitorMIB.setContactInfo("Tivoli Systems Research Triangle Park, NC Cisco Systems 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-ipsecurity@cisco.com")
if mibBuilder.loadTexts:
    ciscoIpSecFlowMonitorMIB.setDescription("This is a MIB Module for monitoring the structures in IPSec-based Virtual Private Networks. The MIB has been designed to be adopted as an IETF standard. Hence Cisco-specific features of IPSec protocol are excluded from this MIB. Acronyms The following acronyms are used in this document: IPSec: Secure IP Protocol VPN: Virtual Private Network ISAKMP: Internet Security Association and Key Exchange Protocol IKE: Internet Key Exchange Protocol SA: Security Association MM: Main Mode - the process of setting up a Phase 1 SA to secure the exchanges required to setup Phase 2 SAs QM: Quick Mode - the process of setting up Phase 2 Security Associations using a Phase 1 SA. Overview of IPsec MIB The MIB contains six major groups of objects which are used to manage the IPSec Protocol. These groups include a Levels Group, a Phase-1 Group, a Phase-2 Group, a History Group, a Failure Group and a TRAP Control Group. The following table illustrates the structure of the IPSec MIB. The Phase 1 group models objects pertaining to IKE negotiations and tunnels. The Phase 2 group models objects pertaining to IPSec data tunnels. The History group is to aid applications that do trending analysis. The Failure group is to enable an operator to do troubleshooting and debugging of the VPN Router. Further, counters are supported to aid Intrusion Detection. In addition to the five major MIB Groups, there are a number of Notifications. The following table illustrates the name and description of the IPSec TRAPs. For a detailed discussion, please refer to the IETF draft draft-ietf-ipsec-flow-monitoring-mib-00.txt.")


# Types definitions


# TEXTUAL-CONVENTIONS



class IPSIpAddress(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
        ValueSizeConstraint(16, 16),
    )

    if mibBuilder.loadTexts:
        description = "An IP V4 or V6 Address."


class IkePeerType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("ipAddrPeer", 1),
          ("namePeer", 2))
    )

    if mibBuilder.loadTexts:
        description = "The type of IPsec Phase-1 IKE peer identity. The IKE peer may be identified by: 1. an IP address, or 2. a host name."


class IkeNegoMode(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("main", 1),
          ("aggressive", 2))
    )

    if mibBuilder.loadTexts:
        description = "The IPsec Phase-1 IKE negotiation mode."


class IkeHashAlgo(TextualConvention, Integer32):
    status = "current"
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
          ("md5", 2),
          ("sha", 3))
    )

    if mibBuilder.loadTexts:
        description = "The hash algorithm used in IPsec Phase-1 IKE negotiations."


class IkeAuthMethod(TextualConvention, Integer32):
    status = "current"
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
          ("preSharedKey", 2),
          ("rsaSig", 3),
          ("rsaEncrypt", 4),
          ("revPublicKey", 5))
    )

    if mibBuilder.loadTexts:
        description = "The authentication method used in IPsec Phase-1 IKE negotiations."


class DiffHellmanGrp(TextualConvention, Integer32):
    status = "current"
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
          ("dhGroup1", 2),
          ("dhGroup2", 3))
    )

    if mibBuilder.loadTexts:
        description = "The Diffie Hellman Group used in negotiations."


class KeyType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("ike", 1),
          ("manual", 2))
    )

    if mibBuilder.loadTexts:
        description = "The type of key used by an IPsec Phase-2 Tunnel."


class EncapMode(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("tunnel", 1),
          ("transport", 2))
    )

    if mibBuilder.loadTexts:
        description = "The encapsulation mode used by an IPsec Phase-2 Tunnel."


class EncryptAlgo(TextualConvention, Integer32):
    status = "current"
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
          ("des", 2),
          ("des3", 3))
    )

    if mibBuilder.loadTexts:
        description = "The encryption algorithm used in negotiations."


class AuthAlgo(TextualConvention, Integer32):
    status = "current"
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
          ("hmacMd5", 2),
          ("hmacSha", 3))
    )

    if mibBuilder.loadTexts:
        description = "The authentication algorithm used by a security association of an IPsec Phase-2 Tunnel."


class CompAlgo(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("ldf", 2))
    )

    if mibBuilder.loadTexts:
        description = "The compression algorithm used by a security association of an IPsec Phase-2 Tunnel."


class EndPtType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("singleIpAddr", 1),
          ("ipAddrRange", 2),
          ("ipSubnet", 3))
    )

    if mibBuilder.loadTexts:
        description = "The type of identity use to specify an IPsec End Point."


class TunnelStatus(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("active", 1),
          ("destroy", 2))
    )

    if mibBuilder.loadTexts:
        description = "The status of a Tunnel. Objects of this type may be used to bring the tunnel down by setting value of this object to destroy(2). Objects of this type cannot be used to create a Tunnel."


class TrapStatus(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )

    if mibBuilder.loadTexts:
        description = "The administrative status for sending a TRAP."


# MIB Managed Objects in the order of their OIDs

_CipSecMIBObjects_ObjectIdentity = ObjectIdentity
cipSecMIBObjects = _CipSecMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1)
)
_CipSecLevels_ObjectIdentity = ObjectIdentity
cipSecLevels = _CipSecLevels_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 1)
)


class _CipSecMibLevel_Type(Integer32):
    """Custom type cipSecMibLevel based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4096),
    )


_CipSecMibLevel_Type.__name__ = "Integer32"
_CipSecMibLevel_Object = MibScalar
cipSecMibLevel = _CipSecMibLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 1, 1),
    _CipSecMibLevel_Type()
)
cipSecMibLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecMibLevel.setStatus("current")
if mibBuilder.loadTexts:
    cipSecMibLevel.setDescription("The level of the IPsec MIB.")
_CipSecPhaseOne_ObjectIdentity = ObjectIdentity
cipSecPhaseOne = _CipSecPhaseOne_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2)
)
_CikeGlobalStats_ObjectIdentity = ObjectIdentity
cikeGlobalStats = _CikeGlobalStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 1)
)
_CikeGlobalActiveTunnels_Type = Gauge32
_CikeGlobalActiveTunnels_Object = MibScalar
cikeGlobalActiveTunnels = _CikeGlobalActiveTunnels_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 1, 1),
    _CikeGlobalActiveTunnels_Type()
)
cikeGlobalActiveTunnels.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeGlobalActiveTunnels.setStatus("current")
if mibBuilder.loadTexts:
    cikeGlobalActiveTunnels.setDescription("The number of currently active IPsec Phase-1 IKE Tunnels.")
_CikeGlobalPreviousTunnels_Type = Counter32
_CikeGlobalPreviousTunnels_Object = MibScalar
cikeGlobalPreviousTunnels = _CikeGlobalPreviousTunnels_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 1, 2),
    _CikeGlobalPreviousTunnels_Type()
)
cikeGlobalPreviousTunnels.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeGlobalPreviousTunnels.setStatus("current")
if mibBuilder.loadTexts:
    cikeGlobalPreviousTunnels.setUnits("SAs")
if mibBuilder.loadTexts:
    cikeGlobalPreviousTunnels.setDescription("The total number of previously active IPsec Phase-1 IKE Tunnels.")
_CikeGlobalInOctets_Type = Counter32
_CikeGlobalInOctets_Object = MibScalar
cikeGlobalInOctets = _CikeGlobalInOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 1, 3),
    _CikeGlobalInOctets_Type()
)
cikeGlobalInOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeGlobalInOctets.setStatus("current")
if mibBuilder.loadTexts:
    cikeGlobalInOctets.setUnits("Octets")
if mibBuilder.loadTexts:
    cikeGlobalInOctets.setDescription("The total number of octets received by all currently and previously active IPsec Phase-1 IKE Tunnels.")
_CikeGlobalInPkts_Type = Counter32
_CikeGlobalInPkts_Object = MibScalar
cikeGlobalInPkts = _CikeGlobalInPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 1, 4),
    _CikeGlobalInPkts_Type()
)
cikeGlobalInPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeGlobalInPkts.setStatus("current")
if mibBuilder.loadTexts:
    cikeGlobalInPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    cikeGlobalInPkts.setDescription("The total number of packets received by all currently and previously active IPsec Phase-1 IKE Tunnels.")
_CikeGlobalInDropPkts_Type = Counter32
_CikeGlobalInDropPkts_Object = MibScalar
cikeGlobalInDropPkts = _CikeGlobalInDropPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 1, 5),
    _CikeGlobalInDropPkts_Type()
)
cikeGlobalInDropPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeGlobalInDropPkts.setStatus("current")
if mibBuilder.loadTexts:
    cikeGlobalInDropPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    cikeGlobalInDropPkts.setDescription("The total number of packets which were dropped during receive processing by all currently and previously active IPsec Phase-1 IKE Tunnels.")
_CikeGlobalInNotifys_Type = Counter32
_CikeGlobalInNotifys_Object = MibScalar
cikeGlobalInNotifys = _CikeGlobalInNotifys_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 1, 6),
    _CikeGlobalInNotifys_Type()
)
cikeGlobalInNotifys.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeGlobalInNotifys.setStatus("current")
if mibBuilder.loadTexts:
    cikeGlobalInNotifys.setUnits("Notification Payloads")
if mibBuilder.loadTexts:
    cikeGlobalInNotifys.setDescription("The total number of notifys received by all currently and previously active IPsec Phase-1 IKE Tunnels.")
_CikeGlobalInP2Exchgs_Type = Counter32
_CikeGlobalInP2Exchgs_Object = MibScalar
cikeGlobalInP2Exchgs = _CikeGlobalInP2Exchgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 1, 7),
    _CikeGlobalInP2Exchgs_Type()
)
cikeGlobalInP2Exchgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeGlobalInP2Exchgs.setStatus("current")
if mibBuilder.loadTexts:
    cikeGlobalInP2Exchgs.setUnits("SA Payloads")
if mibBuilder.loadTexts:
    cikeGlobalInP2Exchgs.setDescription("The total number of IPsec Phase-2 exchanges received by all currently and previously active IPsec Phase-1 IKE Tunnels.")
_CikeGlobalInP2ExchgInvalids_Type = Counter32
_CikeGlobalInP2ExchgInvalids_Object = MibScalar
cikeGlobalInP2ExchgInvalids = _CikeGlobalInP2ExchgInvalids_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 1, 8),
    _CikeGlobalInP2ExchgInvalids_Type()
)
cikeGlobalInP2ExchgInvalids.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeGlobalInP2ExchgInvalids.setStatus("current")
if mibBuilder.loadTexts:
    cikeGlobalInP2ExchgInvalids.setUnits("SA Payloads")
if mibBuilder.loadTexts:
    cikeGlobalInP2ExchgInvalids.setDescription("The total number of IPsec Phase-2 exchanges which were received and found to be invalid by all currently and previously active IPsec Phase-1 IKE Tunnels.")
_CikeGlobalInP2ExchgRejects_Type = Counter32
_CikeGlobalInP2ExchgRejects_Object = MibScalar
cikeGlobalInP2ExchgRejects = _CikeGlobalInP2ExchgRejects_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 1, 9),
    _CikeGlobalInP2ExchgRejects_Type()
)
cikeGlobalInP2ExchgRejects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeGlobalInP2ExchgRejects.setStatus("current")
if mibBuilder.loadTexts:
    cikeGlobalInP2ExchgRejects.setUnits("SA Payloads")
if mibBuilder.loadTexts:
    cikeGlobalInP2ExchgRejects.setDescription("The total number of IPsec Phase-2 exchanges which were received and rejected by all currently and previously active IPsec Phase-1 IKE Tunnels.")
_CikeGlobalInP2SaDelRequests_Type = Counter32
_CikeGlobalInP2SaDelRequests_Object = MibScalar
cikeGlobalInP2SaDelRequests = _CikeGlobalInP2SaDelRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 1, 10),
    _CikeGlobalInP2SaDelRequests_Type()
)
cikeGlobalInP2SaDelRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeGlobalInP2SaDelRequests.setStatus("current")
if mibBuilder.loadTexts:
    cikeGlobalInP2SaDelRequests.setUnits("Notification Payloads")
if mibBuilder.loadTexts:
    cikeGlobalInP2SaDelRequests.setDescription("The total number of IPsec Phase-2 security association delete requests received by all currently and previously active and IPsec Phase-1 IKE Tunnels.")
_CikeGlobalOutOctets_Type = Counter32
_CikeGlobalOutOctets_Object = MibScalar
cikeGlobalOutOctets = _CikeGlobalOutOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 1, 11),
    _CikeGlobalOutOctets_Type()
)
cikeGlobalOutOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeGlobalOutOctets.setStatus("current")
if mibBuilder.loadTexts:
    cikeGlobalOutOctets.setUnits("Octets")
if mibBuilder.loadTexts:
    cikeGlobalOutOctets.setDescription("The total number of octets sent by all currently and previously active and IPsec Phase-1 IKE Tunnels.")
_CikeGlobalOutPkts_Type = Counter32
_CikeGlobalOutPkts_Object = MibScalar
cikeGlobalOutPkts = _CikeGlobalOutPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 1, 12),
    _CikeGlobalOutPkts_Type()
)
cikeGlobalOutPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeGlobalOutPkts.setStatus("current")
if mibBuilder.loadTexts:
    cikeGlobalOutPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    cikeGlobalOutPkts.setDescription("The total number of packets sent by all currently and previously active and IPsec Phase-1 Tunnels.")
_CikeGlobalOutDropPkts_Type = Counter32
_CikeGlobalOutDropPkts_Object = MibScalar
cikeGlobalOutDropPkts = _CikeGlobalOutDropPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 1, 13),
    _CikeGlobalOutDropPkts_Type()
)
cikeGlobalOutDropPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeGlobalOutDropPkts.setStatus("current")
if mibBuilder.loadTexts:
    cikeGlobalOutDropPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    cikeGlobalOutDropPkts.setDescription("The total number of packets which were dropped during send processing by all currently and previously active IPsec Phase-1 IKE Tunnels.")
_CikeGlobalOutNotifys_Type = Counter32
_CikeGlobalOutNotifys_Object = MibScalar
cikeGlobalOutNotifys = _CikeGlobalOutNotifys_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 1, 14),
    _CikeGlobalOutNotifys_Type()
)
cikeGlobalOutNotifys.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeGlobalOutNotifys.setStatus("current")
if mibBuilder.loadTexts:
    cikeGlobalOutNotifys.setUnits("Notification Payloads")
if mibBuilder.loadTexts:
    cikeGlobalOutNotifys.setDescription("The total number of notifys sent by all currently and previously active IPsec Phase-1 IKE Tunnels.")
_CikeGlobalOutP2Exchgs_Type = Counter32
_CikeGlobalOutP2Exchgs_Object = MibScalar
cikeGlobalOutP2Exchgs = _CikeGlobalOutP2Exchgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 1, 15),
    _CikeGlobalOutP2Exchgs_Type()
)
cikeGlobalOutP2Exchgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeGlobalOutP2Exchgs.setStatus("current")
if mibBuilder.loadTexts:
    cikeGlobalOutP2Exchgs.setUnits("SA Payloads")
if mibBuilder.loadTexts:
    cikeGlobalOutP2Exchgs.setDescription("The total number of IPsec Phase-2 exchanges which were sent by all currently and previously active IPsec Phase-1 IKE Tunnels.")
_CikeGlobalOutP2ExchgInvalids_Type = Counter32
_CikeGlobalOutP2ExchgInvalids_Object = MibScalar
cikeGlobalOutP2ExchgInvalids = _CikeGlobalOutP2ExchgInvalids_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 1, 16),
    _CikeGlobalOutP2ExchgInvalids_Type()
)
cikeGlobalOutP2ExchgInvalids.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeGlobalOutP2ExchgInvalids.setStatus("current")
if mibBuilder.loadTexts:
    cikeGlobalOutP2ExchgInvalids.setUnits("SA Payloads")
if mibBuilder.loadTexts:
    cikeGlobalOutP2ExchgInvalids.setDescription("The total number of IPsec Phase-2 exchanges which were sent and found to be invalid by all currently and previously active IPsec Phase-1 Tunnels.")
_CikeGlobalOutP2ExchgRejects_Type = Counter32
_CikeGlobalOutP2ExchgRejects_Object = MibScalar
cikeGlobalOutP2ExchgRejects = _CikeGlobalOutP2ExchgRejects_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 1, 17),
    _CikeGlobalOutP2ExchgRejects_Type()
)
cikeGlobalOutP2ExchgRejects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeGlobalOutP2ExchgRejects.setStatus("current")
if mibBuilder.loadTexts:
    cikeGlobalOutP2ExchgRejects.setUnits("SA Payloads")
if mibBuilder.loadTexts:
    cikeGlobalOutP2ExchgRejects.setDescription("The total number of IPsec Phase-2 exchanges which were sent and rejected by all currently and previously active IPsec Phase-1 IKE Tunnels.")
_CikeGlobalOutP2SaDelRequests_Type = Counter32
_CikeGlobalOutP2SaDelRequests_Object = MibScalar
cikeGlobalOutP2SaDelRequests = _CikeGlobalOutP2SaDelRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 1, 18),
    _CikeGlobalOutP2SaDelRequests_Type()
)
cikeGlobalOutP2SaDelRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeGlobalOutP2SaDelRequests.setStatus("current")
if mibBuilder.loadTexts:
    cikeGlobalOutP2SaDelRequests.setUnits("Notification Payloads")
if mibBuilder.loadTexts:
    cikeGlobalOutP2SaDelRequests.setDescription("The total number of IPsec Phase-2 SA delete requests sent by all currently and previously active IPsec Phase-1 IKE Tunnels.")
_CikeGlobalInitTunnels_Type = Counter32
_CikeGlobalInitTunnels_Object = MibScalar
cikeGlobalInitTunnels = _CikeGlobalInitTunnels_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 1, 19),
    _CikeGlobalInitTunnels_Type()
)
cikeGlobalInitTunnels.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeGlobalInitTunnels.setStatus("current")
if mibBuilder.loadTexts:
    cikeGlobalInitTunnels.setUnits("SAs")
if mibBuilder.loadTexts:
    cikeGlobalInitTunnels.setDescription("The total number of IPsec Phase-1 IKE Tunnels which were locally initiated.")
_CikeGlobalInitTunnelFails_Type = Counter32
_CikeGlobalInitTunnelFails_Object = MibScalar
cikeGlobalInitTunnelFails = _CikeGlobalInitTunnelFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 1, 20),
    _CikeGlobalInitTunnelFails_Type()
)
cikeGlobalInitTunnelFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeGlobalInitTunnelFails.setStatus("current")
if mibBuilder.loadTexts:
    cikeGlobalInitTunnelFails.setUnits("SAs")
if mibBuilder.loadTexts:
    cikeGlobalInitTunnelFails.setDescription("The total number of IPsec Phase-1 IKE Tunnels which were locally initiated and failed to activate.")
_CikeGlobalRespTunnelFails_Type = Counter32
_CikeGlobalRespTunnelFails_Object = MibScalar
cikeGlobalRespTunnelFails = _CikeGlobalRespTunnelFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 1, 21),
    _CikeGlobalRespTunnelFails_Type()
)
cikeGlobalRespTunnelFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeGlobalRespTunnelFails.setStatus("current")
if mibBuilder.loadTexts:
    cikeGlobalRespTunnelFails.setUnits("SAs")
if mibBuilder.loadTexts:
    cikeGlobalRespTunnelFails.setDescription("The total number of IPsec Phase-1 IKE Tunnels which were remotely initiated and failed to activate.")
_CikeGlobalSysCapFails_Type = Counter32
_CikeGlobalSysCapFails_Object = MibScalar
cikeGlobalSysCapFails = _CikeGlobalSysCapFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 1, 22),
    _CikeGlobalSysCapFails_Type()
)
cikeGlobalSysCapFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeGlobalSysCapFails.setStatus("current")
if mibBuilder.loadTexts:
    cikeGlobalSysCapFails.setUnits("Failures")
if mibBuilder.loadTexts:
    cikeGlobalSysCapFails.setDescription("The total number of system capacity failures which occurred during processing of all current and previously active IPsec Phase-1 IKE Tunnels.")
_CikeGlobalAuthFails_Type = Counter32
_CikeGlobalAuthFails_Object = MibScalar
cikeGlobalAuthFails = _CikeGlobalAuthFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 1, 23),
    _CikeGlobalAuthFails_Type()
)
cikeGlobalAuthFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeGlobalAuthFails.setStatus("current")
if mibBuilder.loadTexts:
    cikeGlobalAuthFails.setUnits("Failures")
if mibBuilder.loadTexts:
    cikeGlobalAuthFails.setDescription("The total number of authentications which ended in failure by all current and previous IPsec Phase-1 IKE Tunnels.")
_CikeGlobalDecryptFails_Type = Counter32
_CikeGlobalDecryptFails_Object = MibScalar
cikeGlobalDecryptFails = _CikeGlobalDecryptFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 1, 24),
    _CikeGlobalDecryptFails_Type()
)
cikeGlobalDecryptFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeGlobalDecryptFails.setStatus("current")
if mibBuilder.loadTexts:
    cikeGlobalDecryptFails.setUnits("Failures")
if mibBuilder.loadTexts:
    cikeGlobalDecryptFails.setDescription("The total number of decryptions which ended in failure by all current and previous IPsec Phase-1 IKE Tunnels.")
_CikeGlobalHashValidFails_Type = Counter32
_CikeGlobalHashValidFails_Object = MibScalar
cikeGlobalHashValidFails = _CikeGlobalHashValidFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 1, 25),
    _CikeGlobalHashValidFails_Type()
)
cikeGlobalHashValidFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeGlobalHashValidFails.setStatus("current")
if mibBuilder.loadTexts:
    cikeGlobalHashValidFails.setUnits("Failures")
if mibBuilder.loadTexts:
    cikeGlobalHashValidFails.setDescription("The total number of hash validations which ended in failure by all current and previous IPsec Phase-1 IKE Tunnels.")
_CikeGlobalNoSaFails_Type = Counter32
_CikeGlobalNoSaFails_Object = MibScalar
cikeGlobalNoSaFails = _CikeGlobalNoSaFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 1, 26),
    _CikeGlobalNoSaFails_Type()
)
cikeGlobalNoSaFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeGlobalNoSaFails.setStatus("current")
if mibBuilder.loadTexts:
    cikeGlobalNoSaFails.setUnits("Failures")
if mibBuilder.loadTexts:
    cikeGlobalNoSaFails.setDescription("The total number of non-existent Security Association in failures which occurred during processing of all current and previous IPsec Phase-1 IKE Tunnels.")
_CikePeerTable_Object = MibTable
cikePeerTable = _CikePeerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cikePeerTable.setStatus("current")
if mibBuilder.loadTexts:
    cikePeerTable.setDescription("The IPsec Phase-1 Internet Key Exchange Peer Table. There is one entry in this table for each IPsec Phase-1 IKE peer association which is currently associated with an active IPsec Phase-1 Tunnel. The IPsec Phase-1 IKE Tunnel associated with this IPsec Phase-1 IKE peer association may or may not be currently active.")
_CikePeerEntry_Object = MibTableRow
cikePeerEntry = _CikePeerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 2, 1)
)
cikePeerEntry.setIndexNames(
    (0, "CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePeerLocalType"),
    (0, "CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePeerLocalValue"),
    (0, "CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePeerRemoteType"),
    (0, "CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePeerRemoteValue"),
    (0, "CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePeerIntIndex"),
)
if mibBuilder.loadTexts:
    cikePeerEntry.setStatus("current")
if mibBuilder.loadTexts:
    cikePeerEntry.setDescription("Each entry contains the attributes associated with an IPsec Phase-1 IKE peer association.")
_CikePeerLocalType_Type = IkePeerType
_CikePeerLocalType_Object = MibTableColumn
cikePeerLocalType = _CikePeerLocalType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 2, 1, 1),
    _CikePeerLocalType_Type()
)
cikePeerLocalType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cikePeerLocalType.setStatus("current")
if mibBuilder.loadTexts:
    cikePeerLocalType.setDescription("The type of local peer identity. The local peer may be identified by: 1. an IP address, or 2. a host name.")
_CikePeerLocalValue_Type = DisplayString
_CikePeerLocalValue_Object = MibTableColumn
cikePeerLocalValue = _CikePeerLocalValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 2, 1, 2),
    _CikePeerLocalValue_Type()
)
cikePeerLocalValue.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cikePeerLocalValue.setStatus("current")
if mibBuilder.loadTexts:
    cikePeerLocalValue.setDescription("The value of the local peer identity. If the local peer type is an IP Address, then this is the IP Address used to identify the local peer. If the local peer type is a host name, then this is the host name used to identify the local peer.")
_CikePeerRemoteType_Type = IkePeerType
_CikePeerRemoteType_Object = MibTableColumn
cikePeerRemoteType = _CikePeerRemoteType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 2, 1, 3),
    _CikePeerRemoteType_Type()
)
cikePeerRemoteType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cikePeerRemoteType.setStatus("current")
if mibBuilder.loadTexts:
    cikePeerRemoteType.setDescription("The type of remote peer identity. The remote peer may be identified by: 1. an IP address, or 2. a host name.")
_CikePeerRemoteValue_Type = DisplayString
_CikePeerRemoteValue_Object = MibTableColumn
cikePeerRemoteValue = _CikePeerRemoteValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 2, 1, 4),
    _CikePeerRemoteValue_Type()
)
cikePeerRemoteValue.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cikePeerRemoteValue.setStatus("current")
if mibBuilder.loadTexts:
    cikePeerRemoteValue.setDescription("The value of the remote peer identity. If the remote peer type is an IP Address, then this is the IP Address used to identify the remote peer. If the remote peer type is a host name, then this is the host name used to identify the remote peer.")


class _CikePeerIntIndex_Type(Integer32):
    """Custom type cikePeerIntIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CikePeerIntIndex_Type.__name__ = "Integer32"
_CikePeerIntIndex_Object = MibTableColumn
cikePeerIntIndex = _CikePeerIntIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 2, 1, 5),
    _CikePeerIntIndex_Type()
)
cikePeerIntIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cikePeerIntIndex.setStatus("current")
if mibBuilder.loadTexts:
    cikePeerIntIndex.setDescription("The internal index of the local-remote peer association. This internal index is used to uniquely identify multiple associations between the local and remote peer.")
_CikePeerLocalAddr_Type = IPSIpAddress
_CikePeerLocalAddr_Object = MibTableColumn
cikePeerLocalAddr = _CikePeerLocalAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 2, 1, 6),
    _CikePeerLocalAddr_Type()
)
cikePeerLocalAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikePeerLocalAddr.setStatus("current")
if mibBuilder.loadTexts:
    cikePeerLocalAddr.setDescription("The IP address of the local peer.")
_CikePeerRemoteAddr_Type = IPSIpAddress
_CikePeerRemoteAddr_Object = MibTableColumn
cikePeerRemoteAddr = _CikePeerRemoteAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 2, 1, 7),
    _CikePeerRemoteAddr_Type()
)
cikePeerRemoteAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikePeerRemoteAddr.setStatus("current")
if mibBuilder.loadTexts:
    cikePeerRemoteAddr.setDescription("The IP address of the remote peer.")
_CikePeerActiveTime_Type = TimeInterval
_CikePeerActiveTime_Object = MibTableColumn
cikePeerActiveTime = _CikePeerActiveTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 2, 1, 8),
    _CikePeerActiveTime_Type()
)
cikePeerActiveTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikePeerActiveTime.setStatus("current")
if mibBuilder.loadTexts:
    cikePeerActiveTime.setDescription("The length of time that the peer association has existed in hundredths of a second.")


class _CikePeerActiveTunnelIndex_Type(Integer32):
    """Custom type cikePeerActiveTunnelIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CikePeerActiveTunnelIndex_Type.__name__ = "Integer32"
_CikePeerActiveTunnelIndex_Object = MibTableColumn
cikePeerActiveTunnelIndex = _CikePeerActiveTunnelIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 2, 1, 9),
    _CikePeerActiveTunnelIndex_Type()
)
cikePeerActiveTunnelIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikePeerActiveTunnelIndex.setStatus("current")
if mibBuilder.loadTexts:
    cikePeerActiveTunnelIndex.setDescription("The index of the active IPsec Phase-1 IKE Tunnel (cikeTunIndex in the cikeTunnelTable) for this peer association. If an IPsec Phase-1 IKE Tunnel is not currently active, then the value of this object will be zero.")
_CikeTunnelTable_Object = MibTable
cikeTunnelTable = _CikeTunnelTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 3)
)
if mibBuilder.loadTexts:
    cikeTunnelTable.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunnelTable.setDescription("The IPsec Phase-1 Internet Key Exchange Tunnel Table. There is one entry in this table for each active IPsec Phase-1 IKE Tunnel.")
_CikeTunnelEntry_Object = MibTableRow
cikeTunnelEntry = _CikeTunnelEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 3, 1)
)
cikeTunnelEntry.setIndexNames(
    (0, "CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunIndex"),
)
if mibBuilder.loadTexts:
    cikeTunnelEntry.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunnelEntry.setDescription("Each entry contains the attributes associated with an active IPsec Phase-1 IKE Tunnel.")


class _CikeTunIndex_Type(Integer32):
    """Custom type cikeTunIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CikeTunIndex_Type.__name__ = "Integer32"
_CikeTunIndex_Object = MibTableColumn
cikeTunIndex = _CikeTunIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 3, 1, 1),
    _CikeTunIndex_Type()
)
cikeTunIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cikeTunIndex.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunIndex.setDescription("The index of the IPsec Phase-1 IKE Tunnel Table. The value of the index is a number which begins at one and is incremented with each tunnel that is created. The value of this object will wrap at 2,147,483,647.")
_CikeTunLocalType_Type = IkePeerType
_CikeTunLocalType_Object = MibTableColumn
cikeTunLocalType = _CikeTunLocalType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 3, 1, 2),
    _CikeTunLocalType_Type()
)
cikeTunLocalType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunLocalType.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunLocalType.setDescription("The type of local peer identity. The local peer may be identified by: 1. an IP address, or 2. a host name.")
_CikeTunLocalValue_Type = DisplayString
_CikeTunLocalValue_Object = MibTableColumn
cikeTunLocalValue = _CikeTunLocalValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 3, 1, 3),
    _CikeTunLocalValue_Type()
)
cikeTunLocalValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunLocalValue.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunLocalValue.setDescription("The value of the local peer identity. If the local peer type is an IP Address, then this is the IP Address used to identify the local peer. If the local peer type is a host name, then this is the host name used to identify the local peer.")
_CikeTunLocalAddr_Type = IPSIpAddress
_CikeTunLocalAddr_Object = MibTableColumn
cikeTunLocalAddr = _CikeTunLocalAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 3, 1, 4),
    _CikeTunLocalAddr_Type()
)
cikeTunLocalAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunLocalAddr.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunLocalAddr.setDescription("The IP address of the local endpoint for the IPsec Phase-1 IKE Tunnel.")
_CikeTunLocalName_Type = DisplayString
_CikeTunLocalName_Object = MibTableColumn
cikeTunLocalName = _CikeTunLocalName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 3, 1, 5),
    _CikeTunLocalName_Type()
)
cikeTunLocalName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunLocalName.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunLocalName.setDescription("The DNS name of the local IP address for the IPsec Phase-1 IKE Tunnel. If the DNS name associated with the local tunnel endpoint is not known, then the value of this object will be a NULL string.")
_CikeTunRemoteType_Type = IkePeerType
_CikeTunRemoteType_Object = MibTableColumn
cikeTunRemoteType = _CikeTunRemoteType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 3, 1, 6),
    _CikeTunRemoteType_Type()
)
cikeTunRemoteType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunRemoteType.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunRemoteType.setDescription("The type of remote peer identity. The remote peer may be identified by: 1. an IP address, or 2. a host name.")
_CikeTunRemoteValue_Type = DisplayString
_CikeTunRemoteValue_Object = MibTableColumn
cikeTunRemoteValue = _CikeTunRemoteValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 3, 1, 7),
    _CikeTunRemoteValue_Type()
)
cikeTunRemoteValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunRemoteValue.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunRemoteValue.setDescription("The value of the remote peer identity. If the remote peer type is an IP Address, then this is the IP Address used to identify the remote peer. If the remote peer type is a host name, then this is the host name used to identify the remote peer.")
_CikeTunRemoteAddr_Type = IPSIpAddress
_CikeTunRemoteAddr_Object = MibTableColumn
cikeTunRemoteAddr = _CikeTunRemoteAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 3, 1, 8),
    _CikeTunRemoteAddr_Type()
)
cikeTunRemoteAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunRemoteAddr.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunRemoteAddr.setDescription("The IP address of the remote endpoint for the IPsec Phase-1 IKE Tunnel.")
_CikeTunRemoteName_Type = DisplayString
_CikeTunRemoteName_Object = MibTableColumn
cikeTunRemoteName = _CikeTunRemoteName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 3, 1, 9),
    _CikeTunRemoteName_Type()
)
cikeTunRemoteName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunRemoteName.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunRemoteName.setDescription("The DNS name of the remote IP address of IPsec Phase-1 IKE Tunnel. If the DNS name associated with the remote tunnel endpoint is not known, then the value of this object will be a NULL string.")
_CikeTunNegoMode_Type = IkeNegoMode
_CikeTunNegoMode_Object = MibTableColumn
cikeTunNegoMode = _CikeTunNegoMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 3, 1, 10),
    _CikeTunNegoMode_Type()
)
cikeTunNegoMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunNegoMode.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunNegoMode.setDescription("The negotiation mode of the IPsec Phase-1 IKE Tunnel.")
_CikeTunDiffHellmanGrp_Type = DiffHellmanGrp
_CikeTunDiffHellmanGrp_Object = MibTableColumn
cikeTunDiffHellmanGrp = _CikeTunDiffHellmanGrp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 3, 1, 11),
    _CikeTunDiffHellmanGrp_Type()
)
cikeTunDiffHellmanGrp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunDiffHellmanGrp.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunDiffHellmanGrp.setDescription("The Diffie Hellman Group used in IPsec Phase-1 IKE negotiations.")
_CikeTunEncryptAlgo_Type = EncryptAlgo
_CikeTunEncryptAlgo_Object = MibTableColumn
cikeTunEncryptAlgo = _CikeTunEncryptAlgo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 3, 1, 12),
    _CikeTunEncryptAlgo_Type()
)
cikeTunEncryptAlgo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunEncryptAlgo.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunEncryptAlgo.setDescription("The encryption algorithm used in IPsec Phase-1 IKE negotiations.")
_CikeTunHashAlgo_Type = IkeHashAlgo
_CikeTunHashAlgo_Object = MibTableColumn
cikeTunHashAlgo = _CikeTunHashAlgo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 3, 1, 13),
    _CikeTunHashAlgo_Type()
)
cikeTunHashAlgo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunHashAlgo.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunHashAlgo.setDescription("The hash algorithm used in IPsec Phase-1 IKE negotiations.")
_CikeTunAuthMethod_Type = IkeAuthMethod
_CikeTunAuthMethod_Object = MibTableColumn
cikeTunAuthMethod = _CikeTunAuthMethod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 3, 1, 14),
    _CikeTunAuthMethod_Type()
)
cikeTunAuthMethod.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunAuthMethod.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunAuthMethod.setDescription("The authentication method used in IPsec Phase-1 IKE negotiations.")


class _CikeTunLifeTime_Type(Integer32):
    """Custom type cikeTunLifeTime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CikeTunLifeTime_Type.__name__ = "Integer32"
_CikeTunLifeTime_Object = MibTableColumn
cikeTunLifeTime = _CikeTunLifeTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 3, 1, 15),
    _CikeTunLifeTime_Type()
)
cikeTunLifeTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunLifeTime.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunLifeTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cikeTunLifeTime.setDescription("The negotiated LifeTime of the IPsec Phase-1 IKE Tunnel in seconds.")
_CikeTunActiveTime_Type = TimeInterval
_CikeTunActiveTime_Object = MibTableColumn
cikeTunActiveTime = _CikeTunActiveTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 3, 1, 16),
    _CikeTunActiveTime_Type()
)
cikeTunActiveTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunActiveTime.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunActiveTime.setDescription("The length of time the IPsec Phase-1 IKE tunnel has been active in hundredths of seconds.")


class _CikeTunSaRefreshThreshold_Type(Integer32):
    """Custom type cikeTunSaRefreshThreshold based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CikeTunSaRefreshThreshold_Type.__name__ = "Integer32"
_CikeTunSaRefreshThreshold_Object = MibTableColumn
cikeTunSaRefreshThreshold = _CikeTunSaRefreshThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 3, 1, 17),
    _CikeTunSaRefreshThreshold_Type()
)
cikeTunSaRefreshThreshold.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunSaRefreshThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunSaRefreshThreshold.setUnits("seconds")
if mibBuilder.loadTexts:
    cikeTunSaRefreshThreshold.setDescription("The security association refresh threshold in seconds.")
_CikeTunTotalRefreshes_Type = Counter32
_CikeTunTotalRefreshes_Object = MibTableColumn
cikeTunTotalRefreshes = _CikeTunTotalRefreshes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 3, 1, 18),
    _CikeTunTotalRefreshes_Type()
)
cikeTunTotalRefreshes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunTotalRefreshes.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunTotalRefreshes.setUnits("QM Exchanges")
if mibBuilder.loadTexts:
    cikeTunTotalRefreshes.setDescription("The total number of security associations refreshes performed.")
_CikeTunInOctets_Type = Counter32
_CikeTunInOctets_Object = MibTableColumn
cikeTunInOctets = _CikeTunInOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 3, 1, 19),
    _CikeTunInOctets_Type()
)
cikeTunInOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunInOctets.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunInOctets.setUnits("Octets")
if mibBuilder.loadTexts:
    cikeTunInOctets.setDescription("The total number of octets received by this IPsec Phase-1 IKE Tunnel.")
_CikeTunInPkts_Type = Counter32
_CikeTunInPkts_Object = MibTableColumn
cikeTunInPkts = _CikeTunInPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 3, 1, 20),
    _CikeTunInPkts_Type()
)
cikeTunInPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunInPkts.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunInPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    cikeTunInPkts.setDescription("The total number of packets received by this IPsec Phase-1 IKE Tunnel.")
_CikeTunInDropPkts_Type = Counter32
_CikeTunInDropPkts_Object = MibTableColumn
cikeTunInDropPkts = _CikeTunInDropPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 3, 1, 21),
    _CikeTunInDropPkts_Type()
)
cikeTunInDropPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunInDropPkts.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunInDropPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    cikeTunInDropPkts.setDescription("The total number of packets dropped by this IPsec Phase-1 IKE Tunnel during receive processing.")
_CikeTunInNotifys_Type = Counter32
_CikeTunInNotifys_Object = MibTableColumn
cikeTunInNotifys = _CikeTunInNotifys_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 3, 1, 22),
    _CikeTunInNotifys_Type()
)
cikeTunInNotifys.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunInNotifys.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunInNotifys.setUnits("Notification Payloads")
if mibBuilder.loadTexts:
    cikeTunInNotifys.setDescription("The total number of notifys received by this IPsec Phase-1 IKE Tunnel.")
_CikeTunInP2Exchgs_Type = Counter32
_CikeTunInP2Exchgs_Object = MibTableColumn
cikeTunInP2Exchgs = _CikeTunInP2Exchgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 3, 1, 23),
    _CikeTunInP2Exchgs_Type()
)
cikeTunInP2Exchgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunInP2Exchgs.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunInP2Exchgs.setUnits("SA Payloads")
if mibBuilder.loadTexts:
    cikeTunInP2Exchgs.setDescription("The total number of IPsec Phase-2 exchanges received by this IPsec Phase-1 IKE Tunnel.")
_CikeTunInP2ExchgInvalids_Type = Counter32
_CikeTunInP2ExchgInvalids_Object = MibTableColumn
cikeTunInP2ExchgInvalids = _CikeTunInP2ExchgInvalids_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 3, 1, 24),
    _CikeTunInP2ExchgInvalids_Type()
)
cikeTunInP2ExchgInvalids.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunInP2ExchgInvalids.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunInP2ExchgInvalids.setUnits("SA Payloads")
if mibBuilder.loadTexts:
    cikeTunInP2ExchgInvalids.setDescription("The total number of IPsec Phase-2 exchanges received and found to be invalid by this IPsec Phase-1 IKE Tunnel.")
_CikeTunInP2ExchgRejects_Type = Counter32
_CikeTunInP2ExchgRejects_Object = MibTableColumn
cikeTunInP2ExchgRejects = _CikeTunInP2ExchgRejects_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 3, 1, 25),
    _CikeTunInP2ExchgRejects_Type()
)
cikeTunInP2ExchgRejects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunInP2ExchgRejects.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunInP2ExchgRejects.setUnits("SA Payloads")
if mibBuilder.loadTexts:
    cikeTunInP2ExchgRejects.setDescription("The total number of IPsec Phase-2 exchanges received and rejected by this IPsec Phase-1 Tunnel.")
_CikeTunInP2SaDelRequests_Type = Counter32
_CikeTunInP2SaDelRequests_Object = MibTableColumn
cikeTunInP2SaDelRequests = _CikeTunInP2SaDelRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 3, 1, 26),
    _CikeTunInP2SaDelRequests_Type()
)
cikeTunInP2SaDelRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunInP2SaDelRequests.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunInP2SaDelRequests.setUnits("Notification Payloads")
if mibBuilder.loadTexts:
    cikeTunInP2SaDelRequests.setDescription("The total number of IPsec Phase-2 security association delete requests received by this IPsec Phase-1 IKE Tunnel.")
_CikeTunOutOctets_Type = Counter32
_CikeTunOutOctets_Object = MibTableColumn
cikeTunOutOctets = _CikeTunOutOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 3, 1, 27),
    _CikeTunOutOctets_Type()
)
cikeTunOutOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunOutOctets.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunOutOctets.setUnits("Octets")
if mibBuilder.loadTexts:
    cikeTunOutOctets.setDescription("The total number of octets sent by this IPsec Phase-1 IKE Tunnel.")
_CikeTunOutPkts_Type = Counter32
_CikeTunOutPkts_Object = MibTableColumn
cikeTunOutPkts = _CikeTunOutPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 3, 1, 28),
    _CikeTunOutPkts_Type()
)
cikeTunOutPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunOutPkts.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunOutPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    cikeTunOutPkts.setDescription("The total number of packets sent by this IPsec Phase-1 IKE Tunnel.")
_CikeTunOutDropPkts_Type = Counter32
_CikeTunOutDropPkts_Object = MibTableColumn
cikeTunOutDropPkts = _CikeTunOutDropPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 3, 1, 29),
    _CikeTunOutDropPkts_Type()
)
cikeTunOutDropPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunOutDropPkts.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunOutDropPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    cikeTunOutDropPkts.setDescription("The total number of packets dropped by this IPsec Phase-1 IKE Tunnel during send processing.")
_CikeTunOutNotifys_Type = Counter32
_CikeTunOutNotifys_Object = MibTableColumn
cikeTunOutNotifys = _CikeTunOutNotifys_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 3, 1, 30),
    _CikeTunOutNotifys_Type()
)
cikeTunOutNotifys.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunOutNotifys.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunOutNotifys.setUnits("Notification Payloads")
if mibBuilder.loadTexts:
    cikeTunOutNotifys.setDescription("The total number of notifys sent by this IPsec Phase-1 Tunnel.")
_CikeTunOutP2Exchgs_Type = Counter32
_CikeTunOutP2Exchgs_Object = MibTableColumn
cikeTunOutP2Exchgs = _CikeTunOutP2Exchgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 3, 1, 31),
    _CikeTunOutP2Exchgs_Type()
)
cikeTunOutP2Exchgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunOutP2Exchgs.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunOutP2Exchgs.setUnits("SA Payloads")
if mibBuilder.loadTexts:
    cikeTunOutP2Exchgs.setDescription("The total number of IPsec Phase-2 exchanges sent by this IPsec Phase-1 IKE Tunnel.")
_CikeTunOutP2ExchgInvalids_Type = Counter32
_CikeTunOutP2ExchgInvalids_Object = MibTableColumn
cikeTunOutP2ExchgInvalids = _CikeTunOutP2ExchgInvalids_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 3, 1, 32),
    _CikeTunOutP2ExchgInvalids_Type()
)
cikeTunOutP2ExchgInvalids.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunOutP2ExchgInvalids.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunOutP2ExchgInvalids.setUnits("SA Payloads")
if mibBuilder.loadTexts:
    cikeTunOutP2ExchgInvalids.setDescription("The total number of IPsec Phase-2 exchanges sent and found to be invalid by this IPsec Phase-1 IKE Tunnel.")
_CikeTunOutP2ExchgRejects_Type = Counter32
_CikeTunOutP2ExchgRejects_Object = MibTableColumn
cikeTunOutP2ExchgRejects = _CikeTunOutP2ExchgRejects_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 3, 1, 33),
    _CikeTunOutP2ExchgRejects_Type()
)
cikeTunOutP2ExchgRejects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunOutP2ExchgRejects.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunOutP2ExchgRejects.setUnits("SA Payloads")
if mibBuilder.loadTexts:
    cikeTunOutP2ExchgRejects.setDescription("The total number of IPsec Phase-2 exchanges sent and rejected by this IPsec Phase-1 IKE Tunnel.")
_CikeTunOutP2SaDelRequests_Type = Counter32
_CikeTunOutP2SaDelRequests_Object = MibTableColumn
cikeTunOutP2SaDelRequests = _CikeTunOutP2SaDelRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 3, 1, 34),
    _CikeTunOutP2SaDelRequests_Type()
)
cikeTunOutP2SaDelRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunOutP2SaDelRequests.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunOutP2SaDelRequests.setUnits("Notification Payloads")
if mibBuilder.loadTexts:
    cikeTunOutP2SaDelRequests.setDescription("The total number of IPsec Phase-2 security association delete requests sent by this IPsec Phase-1 IKE Tunnel.")
_CikeTunStatus_Type = TunnelStatus
_CikeTunStatus_Object = MibTableColumn
cikeTunStatus = _CikeTunStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 3, 1, 35),
    _CikeTunStatus_Type()
)
cikeTunStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cikeTunStatus.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunStatus.setDescription("The status of the MIB table row. This object can be used to bring the tunnel down by setting value of this object to destroy(2). This object cannot be used to create a MIB table row.")
_CikePeerCorrTable_Object = MibTable
cikePeerCorrTable = _CikePeerCorrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 4)
)
if mibBuilder.loadTexts:
    cikePeerCorrTable.setStatus("current")
if mibBuilder.loadTexts:
    cikePeerCorrTable.setDescription("The IPsec Phase-1 Internet Key Exchange Peer Association to IPsec Phase-2 Tunnel Correlation Table. There is one entry in this table for each active IPsec Phase-2 Tunnel.")
_CikePeerCorrEntry_Object = MibTableRow
cikePeerCorrEntry = _CikePeerCorrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 4, 1)
)
cikePeerCorrEntry.setIndexNames(
    (0, "CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePeerCorrLocalType"),
    (0, "CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePeerCorrLocalValue"),
    (0, "CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePeerCorrRemoteType"),
    (0, "CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePeerCorrRemoteValue"),
    (0, "CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePeerCorrIntIndex"),
    (0, "CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePeerCorrSeqNum"),
)
if mibBuilder.loadTexts:
    cikePeerCorrEntry.setStatus("current")
if mibBuilder.loadTexts:
    cikePeerCorrEntry.setDescription("Each entry contains the attributes of an IPsec Phase-1 IKE Peer Association to IPsec Phase-2 Tunnel Correlation.")
_CikePeerCorrLocalType_Type = IkePeerType
_CikePeerCorrLocalType_Object = MibTableColumn
cikePeerCorrLocalType = _CikePeerCorrLocalType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 4, 1, 1),
    _CikePeerCorrLocalType_Type()
)
cikePeerCorrLocalType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cikePeerCorrLocalType.setStatus("current")
if mibBuilder.loadTexts:
    cikePeerCorrLocalType.setDescription("The type of local peer identity. The local peer may be identified by: 1. an IP address, or 2. a host name.")
_CikePeerCorrLocalValue_Type = DisplayString
_CikePeerCorrLocalValue_Object = MibTableColumn
cikePeerCorrLocalValue = _CikePeerCorrLocalValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 4, 1, 2),
    _CikePeerCorrLocalValue_Type()
)
cikePeerCorrLocalValue.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cikePeerCorrLocalValue.setStatus("current")
if mibBuilder.loadTexts:
    cikePeerCorrLocalValue.setDescription("The value of the local peer identity. If the local peer type is an IP Address, then this is the IP Address used to identify the local peer. If the local peer type is a host name, then this is the host name used to identify the local peer.")
_CikePeerCorrRemoteType_Type = IkePeerType
_CikePeerCorrRemoteType_Object = MibTableColumn
cikePeerCorrRemoteType = _CikePeerCorrRemoteType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 4, 1, 3),
    _CikePeerCorrRemoteType_Type()
)
cikePeerCorrRemoteType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cikePeerCorrRemoteType.setStatus("current")
if mibBuilder.loadTexts:
    cikePeerCorrRemoteType.setDescription("The type of remote peer identity. The remote peer may be identified by: 1. an IP address, or 2. a host name.")
_CikePeerCorrRemoteValue_Type = DisplayString
_CikePeerCorrRemoteValue_Object = MibTableColumn
cikePeerCorrRemoteValue = _CikePeerCorrRemoteValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 4, 1, 4),
    _CikePeerCorrRemoteValue_Type()
)
cikePeerCorrRemoteValue.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cikePeerCorrRemoteValue.setStatus("current")
if mibBuilder.loadTexts:
    cikePeerCorrRemoteValue.setDescription("The value of the remote peer identity. If the remote peer type is an IP Address, then this is the IP Address used to identify the remote peer. If the remote peer type is a host name, then this is the host name used to identify the remote peer.")


class _CikePeerCorrIntIndex_Type(Integer32):
    """Custom type cikePeerCorrIntIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CikePeerCorrIntIndex_Type.__name__ = "Integer32"
_CikePeerCorrIntIndex_Object = MibTableColumn
cikePeerCorrIntIndex = _CikePeerCorrIntIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 4, 1, 5),
    _CikePeerCorrIntIndex_Type()
)
cikePeerCorrIntIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cikePeerCorrIntIndex.setStatus("current")
if mibBuilder.loadTexts:
    cikePeerCorrIntIndex.setDescription("The internal index of the local-remote peer association. This internal index is used to uniquely identify multiple associations between the local and remote peer.")


class _CikePeerCorrSeqNum_Type(Integer32):
    """Custom type cikePeerCorrSeqNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CikePeerCorrSeqNum_Type.__name__ = "Integer32"
_CikePeerCorrSeqNum_Object = MibTableColumn
cikePeerCorrSeqNum = _CikePeerCorrSeqNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 4, 1, 6),
    _CikePeerCorrSeqNum_Type()
)
cikePeerCorrSeqNum.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cikePeerCorrSeqNum.setStatus("current")
if mibBuilder.loadTexts:
    cikePeerCorrSeqNum.setDescription("The sequence number of the local-remote peer association. This sequence number is used to uniquely identify multiple instances of an unique association between the local and remote peer.")


class _CikePeerCorrIpSecTunIndex_Type(Integer32):
    """Custom type cikePeerCorrIpSecTunIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CikePeerCorrIpSecTunIndex_Type.__name__ = "Integer32"
_CikePeerCorrIpSecTunIndex_Object = MibTableColumn
cikePeerCorrIpSecTunIndex = _CikePeerCorrIpSecTunIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 4, 1, 7),
    _CikePeerCorrIpSecTunIndex_Type()
)
cikePeerCorrIpSecTunIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikePeerCorrIpSecTunIndex.setStatus("current")
if mibBuilder.loadTexts:
    cikePeerCorrIpSecTunIndex.setDescription("The index of the active IPsec Phase-2 Tunnel (cipSecTunIndex in the cipSecTunnelTable) for this IPsec Phase-1 IKE Peer Association.")
_CikePhase1GWStatsTable_Object = MibTable
cikePhase1GWStatsTable = _CikePhase1GWStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 5)
)
if mibBuilder.loadTexts:
    cikePhase1GWStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cikePhase1GWStatsTable.setDescription("Phase-1 IKE stats information is included in this table. Each entry is related to a specific gateway which is identified by 'cmgwIndex'.")
_CikePhase1GWStatsEntry_Object = MibTableRow
cikePhase1GWStatsEntry = _CikePhase1GWStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 5, 1)
)
cikePhase1GWStatsEntry.setIndexNames(
    (0, "CISCO-MEDIA-GATEWAY-MIB", "cmgwIndex"),
)
if mibBuilder.loadTexts:
    cikePhase1GWStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cikePhase1GWStatsEntry.setDescription("Each entry contains the attributes of an Phase-1 IKE stats information for the related gateway. There is only one entry for each gateway. The entry is created when a gateway up and cannot be deleted.")
_CikePhase1GWActiveTunnels_Type = Gauge32
_CikePhase1GWActiveTunnels_Object = MibTableColumn
cikePhase1GWActiveTunnels = _CikePhase1GWActiveTunnels_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 5, 1, 1),
    _CikePhase1GWActiveTunnels_Type()
)
cikePhase1GWActiveTunnels.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikePhase1GWActiveTunnels.setStatus("current")
if mibBuilder.loadTexts:
    cikePhase1GWActiveTunnels.setDescription("The number of currently active IPsec Phase-1 IKE Tunnels.")
_CikePhase1GWPreviousTunnels_Type = Counter32
_CikePhase1GWPreviousTunnels_Object = MibTableColumn
cikePhase1GWPreviousTunnels = _CikePhase1GWPreviousTunnels_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 5, 1, 2),
    _CikePhase1GWPreviousTunnels_Type()
)
cikePhase1GWPreviousTunnels.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikePhase1GWPreviousTunnels.setStatus("current")
if mibBuilder.loadTexts:
    cikePhase1GWPreviousTunnels.setUnits("SAs")
if mibBuilder.loadTexts:
    cikePhase1GWPreviousTunnels.setDescription("The total number of previously active IPsec Phase-1 IKE Tunnels.")
_CikePhase1GWInOctets_Type = Counter32
_CikePhase1GWInOctets_Object = MibTableColumn
cikePhase1GWInOctets = _CikePhase1GWInOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 5, 1, 3),
    _CikePhase1GWInOctets_Type()
)
cikePhase1GWInOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikePhase1GWInOctets.setStatus("current")
if mibBuilder.loadTexts:
    cikePhase1GWInOctets.setUnits("Octets")
if mibBuilder.loadTexts:
    cikePhase1GWInOctets.setDescription("The total number of octets received by all currently and previously active IPsec Phase-1 IKE Tunnels.")
_CikePhase1GWInPkts_Type = Counter32
_CikePhase1GWInPkts_Object = MibTableColumn
cikePhase1GWInPkts = _CikePhase1GWInPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 5, 1, 4),
    _CikePhase1GWInPkts_Type()
)
cikePhase1GWInPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikePhase1GWInPkts.setStatus("current")
if mibBuilder.loadTexts:
    cikePhase1GWInPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    cikePhase1GWInPkts.setDescription("The total number of packets received by all currently and previously active IPsec Phase-1 IKE Tunnels.")
_CikePhase1GWInDropPkts_Type = Counter32
_CikePhase1GWInDropPkts_Object = MibTableColumn
cikePhase1GWInDropPkts = _CikePhase1GWInDropPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 5, 1, 5),
    _CikePhase1GWInDropPkts_Type()
)
cikePhase1GWInDropPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikePhase1GWInDropPkts.setStatus("current")
if mibBuilder.loadTexts:
    cikePhase1GWInDropPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    cikePhase1GWInDropPkts.setDescription("The total number of packets which were dropped during receive processing by all currently and previously active IPsec Phase-1 IKE Tunnels.")
_CikePhase1GWInNotifys_Type = Counter32
_CikePhase1GWInNotifys_Object = MibTableColumn
cikePhase1GWInNotifys = _CikePhase1GWInNotifys_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 5, 1, 6),
    _CikePhase1GWInNotifys_Type()
)
cikePhase1GWInNotifys.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikePhase1GWInNotifys.setStatus("current")
if mibBuilder.loadTexts:
    cikePhase1GWInNotifys.setUnits("Notification Payloads")
if mibBuilder.loadTexts:
    cikePhase1GWInNotifys.setDescription("The total number of notifys received by all currently and previously active IPsec Phase-1 IKE Tunnels.")
_CikePhase1GWInP2Exchgs_Type = Counter32
_CikePhase1GWInP2Exchgs_Object = MibTableColumn
cikePhase1GWInP2Exchgs = _CikePhase1GWInP2Exchgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 5, 1, 7),
    _CikePhase1GWInP2Exchgs_Type()
)
cikePhase1GWInP2Exchgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikePhase1GWInP2Exchgs.setStatus("current")
if mibBuilder.loadTexts:
    cikePhase1GWInP2Exchgs.setUnits("SA Payloads")
if mibBuilder.loadTexts:
    cikePhase1GWInP2Exchgs.setDescription("The total number of IPsec Phase-2 exchanges received by all currently and previously active IPsec Phase-1 IKE Tunnels.")
_CikePhase1GWInP2ExchgInvalids_Type = Counter32
_CikePhase1GWInP2ExchgInvalids_Object = MibTableColumn
cikePhase1GWInP2ExchgInvalids = _CikePhase1GWInP2ExchgInvalids_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 5, 1, 8),
    _CikePhase1GWInP2ExchgInvalids_Type()
)
cikePhase1GWInP2ExchgInvalids.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikePhase1GWInP2ExchgInvalids.setStatus("current")
if mibBuilder.loadTexts:
    cikePhase1GWInP2ExchgInvalids.setUnits("SA Payloads")
if mibBuilder.loadTexts:
    cikePhase1GWInP2ExchgInvalids.setDescription("The total number of IPsec Phase-2 exchanges which were received and found to be invalid by all currently and previously active IPsec Phase-1 IKE Tunnels.")
_CikePhase1GWInP2ExchgRejects_Type = Counter32
_CikePhase1GWInP2ExchgRejects_Object = MibTableColumn
cikePhase1GWInP2ExchgRejects = _CikePhase1GWInP2ExchgRejects_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 5, 1, 9),
    _CikePhase1GWInP2ExchgRejects_Type()
)
cikePhase1GWInP2ExchgRejects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikePhase1GWInP2ExchgRejects.setStatus("current")
if mibBuilder.loadTexts:
    cikePhase1GWInP2ExchgRejects.setUnits("SA Payloads")
if mibBuilder.loadTexts:
    cikePhase1GWInP2ExchgRejects.setDescription("The total number of IPsec Phase-2 exchanges which were received and rejected by all currently and previously active IPsec Phase-1 IKE Tunnels.")
_CikePhase1GWInP2SaDelRequests_Type = Counter32
_CikePhase1GWInP2SaDelRequests_Object = MibTableColumn
cikePhase1GWInP2SaDelRequests = _CikePhase1GWInP2SaDelRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 5, 1, 10),
    _CikePhase1GWInP2SaDelRequests_Type()
)
cikePhase1GWInP2SaDelRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikePhase1GWInP2SaDelRequests.setStatus("current")
if mibBuilder.loadTexts:
    cikePhase1GWInP2SaDelRequests.setUnits("Notification Payloads")
if mibBuilder.loadTexts:
    cikePhase1GWInP2SaDelRequests.setDescription("The total number of IPsec Phase-2 'Security Association' delete requests received by all currently and previously active and IPsec Phase-1 IKE Tunnels.")
_CikePhase1GWOutOctets_Type = Counter32
_CikePhase1GWOutOctets_Object = MibTableColumn
cikePhase1GWOutOctets = _CikePhase1GWOutOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 5, 1, 11),
    _CikePhase1GWOutOctets_Type()
)
cikePhase1GWOutOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikePhase1GWOutOctets.setStatus("current")
if mibBuilder.loadTexts:
    cikePhase1GWOutOctets.setUnits("Octets")
if mibBuilder.loadTexts:
    cikePhase1GWOutOctets.setDescription("The total number of octets sent by all currently and previously active and IPsec Phase-1 IKE Tunnels.")
_CikePhase1GWOutPkts_Type = Counter32
_CikePhase1GWOutPkts_Object = MibTableColumn
cikePhase1GWOutPkts = _CikePhase1GWOutPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 5, 1, 12),
    _CikePhase1GWOutPkts_Type()
)
cikePhase1GWOutPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikePhase1GWOutPkts.setStatus("current")
if mibBuilder.loadTexts:
    cikePhase1GWOutPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    cikePhase1GWOutPkts.setDescription("The total number of packets sent by all currently and previously active and IPsec Phase-1 Tunnels.")
_CikePhase1GWOutDropPkts_Type = Counter32
_CikePhase1GWOutDropPkts_Object = MibTableColumn
cikePhase1GWOutDropPkts = _CikePhase1GWOutDropPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 5, 1, 13),
    _CikePhase1GWOutDropPkts_Type()
)
cikePhase1GWOutDropPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikePhase1GWOutDropPkts.setStatus("current")
if mibBuilder.loadTexts:
    cikePhase1GWOutDropPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    cikePhase1GWOutDropPkts.setDescription("The total number of packets which were dropped during send processing by all currently and previously active IPsec Phase-1 IKE Tunnels.")
_CikePhase1GWOutNotifys_Type = Counter32
_CikePhase1GWOutNotifys_Object = MibTableColumn
cikePhase1GWOutNotifys = _CikePhase1GWOutNotifys_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 5, 1, 14),
    _CikePhase1GWOutNotifys_Type()
)
cikePhase1GWOutNotifys.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikePhase1GWOutNotifys.setStatus("current")
if mibBuilder.loadTexts:
    cikePhase1GWOutNotifys.setUnits("Notification Payloads")
if mibBuilder.loadTexts:
    cikePhase1GWOutNotifys.setDescription("The total number of notifys sent by all currently and previously active IPsec Phase-1 IKE Tunnels.")
_CikePhase1GWOutP2Exchgs_Type = Counter32
_CikePhase1GWOutP2Exchgs_Object = MibTableColumn
cikePhase1GWOutP2Exchgs = _CikePhase1GWOutP2Exchgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 5, 1, 15),
    _CikePhase1GWOutP2Exchgs_Type()
)
cikePhase1GWOutP2Exchgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikePhase1GWOutP2Exchgs.setStatus("current")
if mibBuilder.loadTexts:
    cikePhase1GWOutP2Exchgs.setUnits("SA Payloads")
if mibBuilder.loadTexts:
    cikePhase1GWOutP2Exchgs.setDescription("The total number of IPsec Phase-2 exchanges which were sent by all currently and previously active IPsec Phase-1 IKE Tunnels.")
_CikePhase1GWOutP2ExchgInvalids_Type = Counter32
_CikePhase1GWOutP2ExchgInvalids_Object = MibTableColumn
cikePhase1GWOutP2ExchgInvalids = _CikePhase1GWOutP2ExchgInvalids_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 5, 1, 16),
    _CikePhase1GWOutP2ExchgInvalids_Type()
)
cikePhase1GWOutP2ExchgInvalids.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikePhase1GWOutP2ExchgInvalids.setStatus("current")
if mibBuilder.loadTexts:
    cikePhase1GWOutP2ExchgInvalids.setUnits("SA Payloads")
if mibBuilder.loadTexts:
    cikePhase1GWOutP2ExchgInvalids.setDescription("The total number of IPsec Phase-2 exchanges which were sent and found to be invalid by all currently and previously active IPsec Phase-1 Tunnels.")
_CikePhase1GWOutP2ExchgRejects_Type = Counter32
_CikePhase1GWOutP2ExchgRejects_Object = MibTableColumn
cikePhase1GWOutP2ExchgRejects = _CikePhase1GWOutP2ExchgRejects_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 5, 1, 17),
    _CikePhase1GWOutP2ExchgRejects_Type()
)
cikePhase1GWOutP2ExchgRejects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikePhase1GWOutP2ExchgRejects.setStatus("current")
if mibBuilder.loadTexts:
    cikePhase1GWOutP2ExchgRejects.setUnits("SA Payloads")
if mibBuilder.loadTexts:
    cikePhase1GWOutP2ExchgRejects.setDescription("The total number of IPsec Phase-2 exchanges which were sent and rejected by all currently and previously active IPsec Phase-1 IKE Tunnels.")
_CikePhase1GWOutP2SaDelRequests_Type = Counter32
_CikePhase1GWOutP2SaDelRequests_Object = MibTableColumn
cikePhase1GWOutP2SaDelRequests = _CikePhase1GWOutP2SaDelRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 5, 1, 18),
    _CikePhase1GWOutP2SaDelRequests_Type()
)
cikePhase1GWOutP2SaDelRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikePhase1GWOutP2SaDelRequests.setStatus("current")
if mibBuilder.loadTexts:
    cikePhase1GWOutP2SaDelRequests.setUnits("Notification Payloads")
if mibBuilder.loadTexts:
    cikePhase1GWOutP2SaDelRequests.setDescription("The total number of IPsec Phase-2 SA delete requests sent by all currently and previously active IPsec Phase-1 IKE Tunnels.")
_CikePhase1GWInitTunnels_Type = Counter32
_CikePhase1GWInitTunnels_Object = MibTableColumn
cikePhase1GWInitTunnels = _CikePhase1GWInitTunnels_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 5, 1, 19),
    _CikePhase1GWInitTunnels_Type()
)
cikePhase1GWInitTunnels.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikePhase1GWInitTunnels.setStatus("current")
if mibBuilder.loadTexts:
    cikePhase1GWInitTunnels.setUnits("SAs")
if mibBuilder.loadTexts:
    cikePhase1GWInitTunnels.setDescription("The total number of IPsec Phase-1 IKE Tunnels which were locally initiated.")
_CikePhase1GWInitTunnelFails_Type = Counter32
_CikePhase1GWInitTunnelFails_Object = MibTableColumn
cikePhase1GWInitTunnelFails = _CikePhase1GWInitTunnelFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 5, 1, 20),
    _CikePhase1GWInitTunnelFails_Type()
)
cikePhase1GWInitTunnelFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikePhase1GWInitTunnelFails.setStatus("current")
if mibBuilder.loadTexts:
    cikePhase1GWInitTunnelFails.setUnits("SAs")
if mibBuilder.loadTexts:
    cikePhase1GWInitTunnelFails.setDescription("The total number of IPsec Phase-1 IKE Tunnels which were locally initiated and failed to activate.")
_CikePhase1GWRespTunnelFails_Type = Counter32
_CikePhase1GWRespTunnelFails_Object = MibTableColumn
cikePhase1GWRespTunnelFails = _CikePhase1GWRespTunnelFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 5, 1, 21),
    _CikePhase1GWRespTunnelFails_Type()
)
cikePhase1GWRespTunnelFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikePhase1GWRespTunnelFails.setStatus("current")
if mibBuilder.loadTexts:
    cikePhase1GWRespTunnelFails.setUnits("SAs")
if mibBuilder.loadTexts:
    cikePhase1GWRespTunnelFails.setDescription("The total number of IPsec Phase-1 IKE Tunnels which were remotely initiated and failed to activate.")
_CikePhase1GWSysCapFails_Type = Counter32
_CikePhase1GWSysCapFails_Object = MibTableColumn
cikePhase1GWSysCapFails = _CikePhase1GWSysCapFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 5, 1, 22),
    _CikePhase1GWSysCapFails_Type()
)
cikePhase1GWSysCapFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikePhase1GWSysCapFails.setStatus("current")
if mibBuilder.loadTexts:
    cikePhase1GWSysCapFails.setUnits("Failures")
if mibBuilder.loadTexts:
    cikePhase1GWSysCapFails.setDescription("The total number of system capacity failures which occurred during processing of all current and previously active IPsec Phase-1 IKE Tunnels.")
_CikePhase1GWAuthFails_Type = Counter32
_CikePhase1GWAuthFails_Object = MibTableColumn
cikePhase1GWAuthFails = _CikePhase1GWAuthFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 5, 1, 23),
    _CikePhase1GWAuthFails_Type()
)
cikePhase1GWAuthFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikePhase1GWAuthFails.setStatus("current")
if mibBuilder.loadTexts:
    cikePhase1GWAuthFails.setUnits("Failures")
if mibBuilder.loadTexts:
    cikePhase1GWAuthFails.setDescription("The total number of authentications which ended in failure by all current and previous IPsec Phase-1 IKE Tunnels.")
_CikePhase1GWDecryptFails_Type = Counter32
_CikePhase1GWDecryptFails_Object = MibTableColumn
cikePhase1GWDecryptFails = _CikePhase1GWDecryptFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 5, 1, 24),
    _CikePhase1GWDecryptFails_Type()
)
cikePhase1GWDecryptFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikePhase1GWDecryptFails.setStatus("current")
if mibBuilder.loadTexts:
    cikePhase1GWDecryptFails.setUnits("Failures")
if mibBuilder.loadTexts:
    cikePhase1GWDecryptFails.setDescription("The total number of decryptions which ended in failure by all current and previous IPsec Phase-1 IKE Tunnels.")
_CikePhase1GWHashValidFails_Type = Counter32
_CikePhase1GWHashValidFails_Object = MibTableColumn
cikePhase1GWHashValidFails = _CikePhase1GWHashValidFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 5, 1, 25),
    _CikePhase1GWHashValidFails_Type()
)
cikePhase1GWHashValidFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikePhase1GWHashValidFails.setStatus("current")
if mibBuilder.loadTexts:
    cikePhase1GWHashValidFails.setUnits("Failures")
if mibBuilder.loadTexts:
    cikePhase1GWHashValidFails.setDescription("The total number of hash validations which ended in failure by all current and previous IPsec Phase-1 IKE Tunnels.")
_CikePhase1GWNoSaFails_Type = Counter32
_CikePhase1GWNoSaFails_Object = MibTableColumn
cikePhase1GWNoSaFails = _CikePhase1GWNoSaFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 2, 5, 1, 26),
    _CikePhase1GWNoSaFails_Type()
)
cikePhase1GWNoSaFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikePhase1GWNoSaFails.setStatus("current")
if mibBuilder.loadTexts:
    cikePhase1GWNoSaFails.setUnits("Failures")
if mibBuilder.loadTexts:
    cikePhase1GWNoSaFails.setDescription("The total number of non-existent 'Security Association' failures occurred during processing of current and previous IPsec Phase-1 IKE Tunnels.")
_CipSecPhaseTwo_ObjectIdentity = ObjectIdentity
cipSecPhaseTwo = _CipSecPhaseTwo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3)
)
_CipSecGlobalStats_ObjectIdentity = ObjectIdentity
cipSecGlobalStats = _CipSecGlobalStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 1)
)
_CipSecGlobalActiveTunnels_Type = Gauge32
_CipSecGlobalActiveTunnels_Object = MibScalar
cipSecGlobalActiveTunnels = _CipSecGlobalActiveTunnels_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 1, 1),
    _CipSecGlobalActiveTunnels_Type()
)
cipSecGlobalActiveTunnels.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecGlobalActiveTunnels.setStatus("current")
if mibBuilder.loadTexts:
    cipSecGlobalActiveTunnels.setDescription("The total number of currently active IPsec Phase-2 Tunnels.")
_CipSecGlobalPreviousTunnels_Type = Counter32
_CipSecGlobalPreviousTunnels_Object = MibScalar
cipSecGlobalPreviousTunnels = _CipSecGlobalPreviousTunnels_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 1, 2),
    _CipSecGlobalPreviousTunnels_Type()
)
cipSecGlobalPreviousTunnels.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecGlobalPreviousTunnels.setStatus("current")
if mibBuilder.loadTexts:
    cipSecGlobalPreviousTunnels.setUnits("Phase-2 Tunnels")
if mibBuilder.loadTexts:
    cipSecGlobalPreviousTunnels.setDescription("The total number of previously active IPsec Phase-2 Tunnels.")
_CipSecGlobalInOctets_Type = Counter32
_CipSecGlobalInOctets_Object = MibScalar
cipSecGlobalInOctets = _CipSecGlobalInOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 1, 3),
    _CipSecGlobalInOctets_Type()
)
cipSecGlobalInOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecGlobalInOctets.setStatus("current")
if mibBuilder.loadTexts:
    cipSecGlobalInOctets.setUnits("Octets")
if mibBuilder.loadTexts:
    cipSecGlobalInOctets.setDescription("The total number of octets received by all current and previous IPsec Phase-2 Tunnels. This value is accumulated BEFORE determining whether or not the packet should be decompressed. See also cipSecGlobalInOctWraps for the number of times this counter has wrapped.")
_CipSecGlobalHcInOctets_Type = Counter64
_CipSecGlobalHcInOctets_Object = MibScalar
cipSecGlobalHcInOctets = _CipSecGlobalHcInOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 1, 4),
    _CipSecGlobalHcInOctets_Type()
)
cipSecGlobalHcInOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecGlobalHcInOctets.setStatus("current")
if mibBuilder.loadTexts:
    cipSecGlobalHcInOctets.setDescription("A high capacity count of the total number of octets received by all current and previous IPsec Phase-2 Tunnels. This value is accumulated BEFORE determining whether or not the packet should be decompressed.")
_CipSecGlobalInOctWraps_Type = Counter32
_CipSecGlobalInOctWraps_Object = MibScalar
cipSecGlobalInOctWraps = _CipSecGlobalInOctWraps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 1, 5),
    _CipSecGlobalInOctWraps_Type()
)
cipSecGlobalInOctWraps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecGlobalInOctWraps.setStatus("current")
if mibBuilder.loadTexts:
    cipSecGlobalInOctWraps.setUnits("Integral units")
if mibBuilder.loadTexts:
    cipSecGlobalInOctWraps.setDescription("The number of times the global octets received counter (cipSecGlobalInOctets) has wrapped.")
_CipSecGlobalInDecompOctets_Type = Counter32
_CipSecGlobalInDecompOctets_Object = MibScalar
cipSecGlobalInDecompOctets = _CipSecGlobalInDecompOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 1, 6),
    _CipSecGlobalInDecompOctets_Type()
)
cipSecGlobalInDecompOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecGlobalInDecompOctets.setStatus("current")
if mibBuilder.loadTexts:
    cipSecGlobalInDecompOctets.setUnits("Octets")
if mibBuilder.loadTexts:
    cipSecGlobalInDecompOctets.setDescription("The total number of decompressed octets received by all current and previous IPsec Phase-2 Tunnels. This value is accumulated AFTER the packet is decompressed. If compression is not being used, this value will match the value of cipSecGlobalInOctets. See also cipSecGlobalInDecompOctWraps for the number of times this counter has wrapped.")
_CipSecGlobalHcInDecompOctets_Type = Counter64
_CipSecGlobalHcInDecompOctets_Object = MibScalar
cipSecGlobalHcInDecompOctets = _CipSecGlobalHcInDecompOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 1, 7),
    _CipSecGlobalHcInDecompOctets_Type()
)
cipSecGlobalHcInDecompOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecGlobalHcInDecompOctets.setStatus("current")
if mibBuilder.loadTexts:
    cipSecGlobalHcInDecompOctets.setDescription("A high capacity count of the total number of decompressed octets received by all current and previous IPsec Phase-2 Tunnels. This value is accumulated AFTER the packet is decompressed. If compression is not being used, this value will match the value of cipSecGlobalHcInOctets.")
_CipSecGlobalInDecompOctWraps_Type = Counter32
_CipSecGlobalInDecompOctWraps_Object = MibScalar
cipSecGlobalInDecompOctWraps = _CipSecGlobalInDecompOctWraps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 1, 8),
    _CipSecGlobalInDecompOctWraps_Type()
)
cipSecGlobalInDecompOctWraps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecGlobalInDecompOctWraps.setStatus("current")
if mibBuilder.loadTexts:
    cipSecGlobalInDecompOctWraps.setUnits("Integral units")
if mibBuilder.loadTexts:
    cipSecGlobalInDecompOctWraps.setDescription("The number of times the global decompressed octets received counter (cipSecGlobalInDecompOctets) has wrapped.")
_CipSecGlobalInPkts_Type = Counter32
_CipSecGlobalInPkts_Object = MibScalar
cipSecGlobalInPkts = _CipSecGlobalInPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 1, 9),
    _CipSecGlobalInPkts_Type()
)
cipSecGlobalInPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecGlobalInPkts.setStatus("current")
if mibBuilder.loadTexts:
    cipSecGlobalInPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    cipSecGlobalInPkts.setDescription("The total number of packets received by all current and previous IPsec Phase-2 Tunnels.")
_CipSecGlobalInDrops_Type = Counter32
_CipSecGlobalInDrops_Object = MibScalar
cipSecGlobalInDrops = _CipSecGlobalInDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 1, 10),
    _CipSecGlobalInDrops_Type()
)
cipSecGlobalInDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecGlobalInDrops.setStatus("current")
if mibBuilder.loadTexts:
    cipSecGlobalInDrops.setUnits("Packets")
if mibBuilder.loadTexts:
    cipSecGlobalInDrops.setDescription("The total number of packets dropped during receive processing by all current and previous IPsec Phase-2 Tunnels. This count does NOT include packets dropped due to Anti-Replay processing.")
_CipSecGlobalInReplayDrops_Type = Counter32
_CipSecGlobalInReplayDrops_Object = MibScalar
cipSecGlobalInReplayDrops = _CipSecGlobalInReplayDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 1, 11),
    _CipSecGlobalInReplayDrops_Type()
)
cipSecGlobalInReplayDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecGlobalInReplayDrops.setStatus("current")
if mibBuilder.loadTexts:
    cipSecGlobalInReplayDrops.setUnits("Packets")
if mibBuilder.loadTexts:
    cipSecGlobalInReplayDrops.setDescription("The total number of packets dropped during receive processing due to Anti-Replay processing by all current and previous IPsec Phase-2 Tunnels.")
_CipSecGlobalInAuths_Type = Counter32
_CipSecGlobalInAuths_Object = MibScalar
cipSecGlobalInAuths = _CipSecGlobalInAuths_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 1, 12),
    _CipSecGlobalInAuths_Type()
)
cipSecGlobalInAuths.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecGlobalInAuths.setStatus("current")
if mibBuilder.loadTexts:
    cipSecGlobalInAuths.setUnits("Events")
if mibBuilder.loadTexts:
    cipSecGlobalInAuths.setDescription("The total number of inbound authentication's performed by all current and previous IPsec Phase-2 Tunnels.")
_CipSecGlobalInAuthFails_Type = Counter32
_CipSecGlobalInAuthFails_Object = MibScalar
cipSecGlobalInAuthFails = _CipSecGlobalInAuthFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 1, 13),
    _CipSecGlobalInAuthFails_Type()
)
cipSecGlobalInAuthFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecGlobalInAuthFails.setStatus("current")
if mibBuilder.loadTexts:
    cipSecGlobalInAuthFails.setUnits("Failures")
if mibBuilder.loadTexts:
    cipSecGlobalInAuthFails.setDescription("The total number of inbound authentication's which ended in failure by all current and previous IPsec Phase-2 Tunnels.")
_CipSecGlobalInDecrypts_Type = Counter32
_CipSecGlobalInDecrypts_Object = MibScalar
cipSecGlobalInDecrypts = _CipSecGlobalInDecrypts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 1, 14),
    _CipSecGlobalInDecrypts_Type()
)
cipSecGlobalInDecrypts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecGlobalInDecrypts.setStatus("current")
if mibBuilder.loadTexts:
    cipSecGlobalInDecrypts.setUnits("Packets")
if mibBuilder.loadTexts:
    cipSecGlobalInDecrypts.setDescription("The total number of inbound decryption's performed by all current and previous IPsec Phase-2 Tunnels.")
_CipSecGlobalInDecryptFails_Type = Counter32
_CipSecGlobalInDecryptFails_Object = MibScalar
cipSecGlobalInDecryptFails = _CipSecGlobalInDecryptFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 1, 15),
    _CipSecGlobalInDecryptFails_Type()
)
cipSecGlobalInDecryptFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecGlobalInDecryptFails.setStatus("current")
if mibBuilder.loadTexts:
    cipSecGlobalInDecryptFails.setUnits("Packets")
if mibBuilder.loadTexts:
    cipSecGlobalInDecryptFails.setDescription("The total number of inbound decryption's which ended in failure by all current and previous IPsec Phase-2 Tunnels.")
_CipSecGlobalOutOctets_Type = Counter32
_CipSecGlobalOutOctets_Object = MibScalar
cipSecGlobalOutOctets = _CipSecGlobalOutOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 1, 16),
    _CipSecGlobalOutOctets_Type()
)
cipSecGlobalOutOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecGlobalOutOctets.setStatus("current")
if mibBuilder.loadTexts:
    cipSecGlobalOutOctets.setUnits("Octets")
if mibBuilder.loadTexts:
    cipSecGlobalOutOctets.setDescription("The total number of octets sent by all current and previous IPsec Phase-2 Tunnels. This value is accumulated AFTER determining whether or not the packet should be compressed. See also cipSecGlobalOutOctWraps for the number of times this counter has wrapped.")
_CipSecGlobalHcOutOctets_Type = Counter64
_CipSecGlobalHcOutOctets_Object = MibScalar
cipSecGlobalHcOutOctets = _CipSecGlobalHcOutOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 1, 17),
    _CipSecGlobalHcOutOctets_Type()
)
cipSecGlobalHcOutOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecGlobalHcOutOctets.setStatus("current")
if mibBuilder.loadTexts:
    cipSecGlobalHcOutOctets.setDescription("A high capacity count of the total number of octets sent by all current and previous IPsec Phase-2 Tunnels. This value is accumulated AFTER determining whether or not the packet should be compressed.")
_CipSecGlobalOutOctWraps_Type = Counter32
_CipSecGlobalOutOctWraps_Object = MibScalar
cipSecGlobalOutOctWraps = _CipSecGlobalOutOctWraps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 1, 18),
    _CipSecGlobalOutOctWraps_Type()
)
cipSecGlobalOutOctWraps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecGlobalOutOctWraps.setStatus("current")
if mibBuilder.loadTexts:
    cipSecGlobalOutOctWraps.setUnits("Integral units")
if mibBuilder.loadTexts:
    cipSecGlobalOutOctWraps.setDescription("The number of times the global octets sent counter (cipSecGlobalOutOctets) has wrapped.")
_CipSecGlobalOutUncompOctets_Type = Counter32
_CipSecGlobalOutUncompOctets_Object = MibScalar
cipSecGlobalOutUncompOctets = _CipSecGlobalOutUncompOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 1, 19),
    _CipSecGlobalOutUncompOctets_Type()
)
cipSecGlobalOutUncompOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecGlobalOutUncompOctets.setStatus("current")
if mibBuilder.loadTexts:
    cipSecGlobalOutUncompOctets.setUnits("Octets")
if mibBuilder.loadTexts:
    cipSecGlobalOutUncompOctets.setDescription("The total number of uncompressed octets sent by all current and previous IPsec Phase-2 Tunnels. This value is accumulated BEFORE the packet is compressed. If compression is not being used, this value will match the value of cipSecGlobalOutOctets. See also cipSecGlobalOutDecompOctWraps for the number of times this counter has wrapped.")
_CipSecGlobalHcOutUncompOctets_Type = Counter64
_CipSecGlobalHcOutUncompOctets_Object = MibScalar
cipSecGlobalHcOutUncompOctets = _CipSecGlobalHcOutUncompOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 1, 20),
    _CipSecGlobalHcOutUncompOctets_Type()
)
cipSecGlobalHcOutUncompOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecGlobalHcOutUncompOctets.setStatus("current")
if mibBuilder.loadTexts:
    cipSecGlobalHcOutUncompOctets.setUnits("Octets")
if mibBuilder.loadTexts:
    cipSecGlobalHcOutUncompOctets.setDescription("A high capacity count of the total number of uncompressed octets sent by all current and previous IPsec Phase-2 Tunnels. This value is accumulated BEFORE the packet is compressed. If compression is not being used, this value will match the value of cipSecGlobalHcOutOctets.")
_CipSecGlobalOutUncompOctWraps_Type = Counter32
_CipSecGlobalOutUncompOctWraps_Object = MibScalar
cipSecGlobalOutUncompOctWraps = _CipSecGlobalOutUncompOctWraps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 1, 21),
    _CipSecGlobalOutUncompOctWraps_Type()
)
cipSecGlobalOutUncompOctWraps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecGlobalOutUncompOctWraps.setStatus("current")
if mibBuilder.loadTexts:
    cipSecGlobalOutUncompOctWraps.setUnits("Integral units")
if mibBuilder.loadTexts:
    cipSecGlobalOutUncompOctWraps.setDescription("The number of times the global uncompressed octets sent counter (cipSecGlobalOutUncompOctets) has wrapped.")
_CipSecGlobalOutPkts_Type = Counter32
_CipSecGlobalOutPkts_Object = MibScalar
cipSecGlobalOutPkts = _CipSecGlobalOutPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 1, 22),
    _CipSecGlobalOutPkts_Type()
)
cipSecGlobalOutPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecGlobalOutPkts.setStatus("current")
if mibBuilder.loadTexts:
    cipSecGlobalOutPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    cipSecGlobalOutPkts.setDescription("The total number of packets sent by all current and previous IPsec Phase-2 Tunnels.")
_CipSecGlobalOutDrops_Type = Counter32
_CipSecGlobalOutDrops_Object = MibScalar
cipSecGlobalOutDrops = _CipSecGlobalOutDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 1, 23),
    _CipSecGlobalOutDrops_Type()
)
cipSecGlobalOutDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecGlobalOutDrops.setStatus("current")
if mibBuilder.loadTexts:
    cipSecGlobalOutDrops.setUnits("Packets")
if mibBuilder.loadTexts:
    cipSecGlobalOutDrops.setDescription("The total number of packets dropped during send processing by all current and previous IPsec Phase-2 Tunnels.")
_CipSecGlobalOutAuths_Type = Counter32
_CipSecGlobalOutAuths_Object = MibScalar
cipSecGlobalOutAuths = _CipSecGlobalOutAuths_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 1, 24),
    _CipSecGlobalOutAuths_Type()
)
cipSecGlobalOutAuths.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecGlobalOutAuths.setStatus("current")
if mibBuilder.loadTexts:
    cipSecGlobalOutAuths.setUnits("Events")
if mibBuilder.loadTexts:
    cipSecGlobalOutAuths.setDescription("The total number of outbound authentication's performed by all current and previous IPsec Phase-2 Tunnels.")
_CipSecGlobalOutAuthFails_Type = Counter32
_CipSecGlobalOutAuthFails_Object = MibScalar
cipSecGlobalOutAuthFails = _CipSecGlobalOutAuthFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 1, 25),
    _CipSecGlobalOutAuthFails_Type()
)
cipSecGlobalOutAuthFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecGlobalOutAuthFails.setStatus("current")
if mibBuilder.loadTexts:
    cipSecGlobalOutAuthFails.setUnits("Failures")
if mibBuilder.loadTexts:
    cipSecGlobalOutAuthFails.setDescription("The total number of outbound authentication's which ended in failure by all current and previous IPsec Phase-2 Tunnels.")
_CipSecGlobalOutEncrypts_Type = Counter32
_CipSecGlobalOutEncrypts_Object = MibScalar
cipSecGlobalOutEncrypts = _CipSecGlobalOutEncrypts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 1, 26),
    _CipSecGlobalOutEncrypts_Type()
)
cipSecGlobalOutEncrypts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecGlobalOutEncrypts.setStatus("current")
if mibBuilder.loadTexts:
    cipSecGlobalOutEncrypts.setUnits("Packets")
if mibBuilder.loadTexts:
    cipSecGlobalOutEncrypts.setDescription("The total number of outbound encryption's performed by all current and previous IPsec Phase-2 Tunnels.")
_CipSecGlobalOutEncryptFails_Type = Counter32
_CipSecGlobalOutEncryptFails_Object = MibScalar
cipSecGlobalOutEncryptFails = _CipSecGlobalOutEncryptFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 1, 27),
    _CipSecGlobalOutEncryptFails_Type()
)
cipSecGlobalOutEncryptFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecGlobalOutEncryptFails.setStatus("current")
if mibBuilder.loadTexts:
    cipSecGlobalOutEncryptFails.setUnits("Failures")
if mibBuilder.loadTexts:
    cipSecGlobalOutEncryptFails.setDescription("The total number of outbound encryption's which ended in failure by all current and previous IPsec Phase-2 Tunnels.")
_CipSecGlobalProtocolUseFails_Type = Counter32
_CipSecGlobalProtocolUseFails_Object = MibScalar
cipSecGlobalProtocolUseFails = _CipSecGlobalProtocolUseFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 1, 28),
    _CipSecGlobalProtocolUseFails_Type()
)
cipSecGlobalProtocolUseFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecGlobalProtocolUseFails.setStatus("current")
if mibBuilder.loadTexts:
    cipSecGlobalProtocolUseFails.setUnits("Failures")
if mibBuilder.loadTexts:
    cipSecGlobalProtocolUseFails.setDescription("The total number of protocol use failures which occurred during processing of all current and previously active IPsec Phase-2 Tunnels.")
_CipSecGlobalNoSaFails_Type = Counter32
_CipSecGlobalNoSaFails_Object = MibScalar
cipSecGlobalNoSaFails = _CipSecGlobalNoSaFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 1, 29),
    _CipSecGlobalNoSaFails_Type()
)
cipSecGlobalNoSaFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecGlobalNoSaFails.setStatus("current")
if mibBuilder.loadTexts:
    cipSecGlobalNoSaFails.setUnits("Failures")
if mibBuilder.loadTexts:
    cipSecGlobalNoSaFails.setDescription("The total number of non-existent Security Association in failures which occurred during processing of all current and previous IPsec Phase-2 Tunnels.")
_CipSecGlobalSysCapFails_Type = Counter32
_CipSecGlobalSysCapFails_Object = MibScalar
cipSecGlobalSysCapFails = _CipSecGlobalSysCapFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 1, 30),
    _CipSecGlobalSysCapFails_Type()
)
cipSecGlobalSysCapFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecGlobalSysCapFails.setStatus("current")
if mibBuilder.loadTexts:
    cipSecGlobalSysCapFails.setUnits("Failures")
if mibBuilder.loadTexts:
    cipSecGlobalSysCapFails.setDescription("The total number of system capacity failures which occurred during processing of all current and previously active IPsec Phase-2 Tunnels.")
_CipSecTunnelTable_Object = MibTable
cipSecTunnelTable = _CipSecTunnelTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2)
)
if mibBuilder.loadTexts:
    cipSecTunnelTable.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunnelTable.setDescription("The IPsec Phase-2 Tunnel Table. There is one entry in this table for each active IPsec Phase-2 Tunnel.")
_CipSecTunnelEntry_Object = MibTableRow
cipSecTunnelEntry = _CipSecTunnelEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1)
)
cipSecTunnelEntry.setIndexNames(
    (0, "CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunIndex"),
)
if mibBuilder.loadTexts:
    cipSecTunnelEntry.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunnelEntry.setDescription("Each entry contains the attributes associated with an active IPsec Phase-2 Tunnel.")


class _CipSecTunIndex_Type(Integer32):
    """Custom type cipSecTunIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CipSecTunIndex_Type.__name__ = "Integer32"
_CipSecTunIndex_Object = MibTableColumn
cipSecTunIndex = _CipSecTunIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1, 1),
    _CipSecTunIndex_Type()
)
cipSecTunIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cipSecTunIndex.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunIndex.setDescription("The index of the IPsec Phase-2 Tunnel Table. The value of the index is a number which begins at one and is incremented with each tunnel that is created. The value of this object will wrap at 2,147,483,647.")


class _CipSecTunIkeTunnelIndex_Type(Integer32):
    """Custom type cipSecTunIkeTunnelIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CipSecTunIkeTunnelIndex_Type.__name__ = "Integer32"
_CipSecTunIkeTunnelIndex_Object = MibTableColumn
cipSecTunIkeTunnelIndex = _CipSecTunIkeTunnelIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1, 2),
    _CipSecTunIkeTunnelIndex_Type()
)
cipSecTunIkeTunnelIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunIkeTunnelIndex.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunIkeTunnelIndex.setDescription("The index of the associated IPsec Phase-1 IKE Tunnel. (cikeTunIndex in the cikeTunnelTable)")
_CipSecTunIkeTunnelAlive_Type = TruthValue
_CipSecTunIkeTunnelAlive_Object = MibTableColumn
cipSecTunIkeTunnelAlive = _CipSecTunIkeTunnelAlive_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1, 3),
    _CipSecTunIkeTunnelAlive_Type()
)
cipSecTunIkeTunnelAlive.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunIkeTunnelAlive.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunIkeTunnelAlive.setDescription("An indicator which specifies whether or not the IPsec Phase-1 IKE Tunnel currently exists.")
_CipSecTunLocalAddr_Type = IPSIpAddress
_CipSecTunLocalAddr_Object = MibTableColumn
cipSecTunLocalAddr = _CipSecTunLocalAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1, 4),
    _CipSecTunLocalAddr_Type()
)
cipSecTunLocalAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunLocalAddr.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunLocalAddr.setDescription("The IP address of the local endpoint for the IPsec Phase-2 Tunnel.")
_CipSecTunRemoteAddr_Type = IPSIpAddress
_CipSecTunRemoteAddr_Object = MibTableColumn
cipSecTunRemoteAddr = _CipSecTunRemoteAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1, 5),
    _CipSecTunRemoteAddr_Type()
)
cipSecTunRemoteAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunRemoteAddr.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunRemoteAddr.setDescription("The IP address of the remote endpoint for the IPsec Phase-2 Tunnel.")
_CipSecTunKeyType_Type = KeyType
_CipSecTunKeyType_Object = MibTableColumn
cipSecTunKeyType = _CipSecTunKeyType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1, 6),
    _CipSecTunKeyType_Type()
)
cipSecTunKeyType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunKeyType.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunKeyType.setDescription("The type of key used by the IPsec Phase-2 Tunnel.")
_CipSecTunEncapMode_Type = EncapMode
_CipSecTunEncapMode_Object = MibTableColumn
cipSecTunEncapMode = _CipSecTunEncapMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1, 7),
    _CipSecTunEncapMode_Type()
)
cipSecTunEncapMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunEncapMode.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunEncapMode.setDescription("The encapsulation mode used by the IPsec Phase-2 Tunnel.")


class _CipSecTunLifeSize_Type(Integer32):
    """Custom type cipSecTunLifeSize based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CipSecTunLifeSize_Type.__name__ = "Integer32"
_CipSecTunLifeSize_Object = MibTableColumn
cipSecTunLifeSize = _CipSecTunLifeSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1, 8),
    _CipSecTunLifeSize_Type()
)
cipSecTunLifeSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunLifeSize.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunLifeSize.setUnits("KBytes")
if mibBuilder.loadTexts:
    cipSecTunLifeSize.setDescription("The negotiated LifeSize of the IPsec Phase-2 Tunnel in kilobytes.")


class _CipSecTunLifeTime_Type(Integer32):
    """Custom type cipSecTunLifeTime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CipSecTunLifeTime_Type.__name__ = "Integer32"
_CipSecTunLifeTime_Object = MibTableColumn
cipSecTunLifeTime = _CipSecTunLifeTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1, 9),
    _CipSecTunLifeTime_Type()
)
cipSecTunLifeTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunLifeTime.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunLifeTime.setUnits("Seconds")
if mibBuilder.loadTexts:
    cipSecTunLifeTime.setDescription("The negotiated LifeTime of the IPsec Phase-2 Tunnel in seconds.")
_CipSecTunActiveTime_Type = TimeInterval
_CipSecTunActiveTime_Object = MibTableColumn
cipSecTunActiveTime = _CipSecTunActiveTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1, 10),
    _CipSecTunActiveTime_Type()
)
cipSecTunActiveTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunActiveTime.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunActiveTime.setDescription("The length of time the IPsec Phase-2 Tunnel has been active in hundredths of seconds.")


class _CipSecTunSaLifeSizeThreshold_Type(Integer32):
    """Custom type cipSecTunSaLifeSizeThreshold based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CipSecTunSaLifeSizeThreshold_Type.__name__ = "Integer32"
_CipSecTunSaLifeSizeThreshold_Object = MibTableColumn
cipSecTunSaLifeSizeThreshold = _CipSecTunSaLifeSizeThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1, 11),
    _CipSecTunSaLifeSizeThreshold_Type()
)
cipSecTunSaLifeSizeThreshold.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunSaLifeSizeThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunSaLifeSizeThreshold.setUnits("KBytes")
if mibBuilder.loadTexts:
    cipSecTunSaLifeSizeThreshold.setDescription("The security association LifeSize refresh threshold in kilobytes.")


class _CipSecTunSaLifeTimeThreshold_Type(Integer32):
    """Custom type cipSecTunSaLifeTimeThreshold based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CipSecTunSaLifeTimeThreshold_Type.__name__ = "Integer32"
_CipSecTunSaLifeTimeThreshold_Object = MibTableColumn
cipSecTunSaLifeTimeThreshold = _CipSecTunSaLifeTimeThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1, 12),
    _CipSecTunSaLifeTimeThreshold_Type()
)
cipSecTunSaLifeTimeThreshold.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunSaLifeTimeThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunSaLifeTimeThreshold.setUnits("Seconds")
if mibBuilder.loadTexts:
    cipSecTunSaLifeTimeThreshold.setDescription("The security association LifeTime refresh threshold in seconds.")
_CipSecTunTotalRefreshes_Type = Counter32
_CipSecTunTotalRefreshes_Object = MibTableColumn
cipSecTunTotalRefreshes = _CipSecTunTotalRefreshes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1, 13),
    _CipSecTunTotalRefreshes_Type()
)
cipSecTunTotalRefreshes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunTotalRefreshes.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunTotalRefreshes.setUnits("QM Exchanges")
if mibBuilder.loadTexts:
    cipSecTunTotalRefreshes.setDescription("The total number of security association refreshes performed.")
_CipSecTunExpiredSaInstances_Type = Counter32
_CipSecTunExpiredSaInstances_Object = MibTableColumn
cipSecTunExpiredSaInstances = _CipSecTunExpiredSaInstances_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1, 14),
    _CipSecTunExpiredSaInstances_Type()
)
cipSecTunExpiredSaInstances.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunExpiredSaInstances.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunExpiredSaInstances.setUnits("SAs")
if mibBuilder.loadTexts:
    cipSecTunExpiredSaInstances.setDescription("The total number of security associations which have expired.")
_CipSecTunCurrentSaInstances_Type = Gauge32
_CipSecTunCurrentSaInstances_Object = MibTableColumn
cipSecTunCurrentSaInstances = _CipSecTunCurrentSaInstances_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1, 15),
    _CipSecTunCurrentSaInstances_Type()
)
cipSecTunCurrentSaInstances.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunCurrentSaInstances.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunCurrentSaInstances.setDescription("The number of security associations which are currently active or expiring.")
_CipSecTunInSaDiffHellmanGrp_Type = DiffHellmanGrp
_CipSecTunInSaDiffHellmanGrp_Object = MibTableColumn
cipSecTunInSaDiffHellmanGrp = _CipSecTunInSaDiffHellmanGrp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1, 16),
    _CipSecTunInSaDiffHellmanGrp_Type()
)
cipSecTunInSaDiffHellmanGrp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunInSaDiffHellmanGrp.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunInSaDiffHellmanGrp.setDescription("The Diffie Hellman Group used by the inbound security association of the IPsec Phase-2 Tunnel.")
_CipSecTunInSaEncryptAlgo_Type = EncryptAlgo
_CipSecTunInSaEncryptAlgo_Object = MibTableColumn
cipSecTunInSaEncryptAlgo = _CipSecTunInSaEncryptAlgo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1, 17),
    _CipSecTunInSaEncryptAlgo_Type()
)
cipSecTunInSaEncryptAlgo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunInSaEncryptAlgo.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunInSaEncryptAlgo.setDescription("The encryption algorithm used by the inbound security association of the IPsec Phase-2 Tunnel.")
_CipSecTunInSaAhAuthAlgo_Type = AuthAlgo
_CipSecTunInSaAhAuthAlgo_Object = MibTableColumn
cipSecTunInSaAhAuthAlgo = _CipSecTunInSaAhAuthAlgo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1, 18),
    _CipSecTunInSaAhAuthAlgo_Type()
)
cipSecTunInSaAhAuthAlgo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunInSaAhAuthAlgo.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunInSaAhAuthAlgo.setDescription("The authentication algorithm used by the inbound authentication header (AH) security association of the IPsec Phase-2 Tunnel.")
_CipSecTunInSaEspAuthAlgo_Type = AuthAlgo
_CipSecTunInSaEspAuthAlgo_Object = MibTableColumn
cipSecTunInSaEspAuthAlgo = _CipSecTunInSaEspAuthAlgo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1, 19),
    _CipSecTunInSaEspAuthAlgo_Type()
)
cipSecTunInSaEspAuthAlgo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunInSaEspAuthAlgo.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunInSaEspAuthAlgo.setDescription("The authentication algorithm used by the inbound encapsulation security protocol (ESP) security association of the IPsec Phase-2 Tunnel.")
_CipSecTunInSaDecompAlgo_Type = CompAlgo
_CipSecTunInSaDecompAlgo_Object = MibTableColumn
cipSecTunInSaDecompAlgo = _CipSecTunInSaDecompAlgo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1, 20),
    _CipSecTunInSaDecompAlgo_Type()
)
cipSecTunInSaDecompAlgo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunInSaDecompAlgo.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunInSaDecompAlgo.setDescription("The decompression algorithm used by the inbound security association of the IPsec Phase-2 Tunnel.")
_CipSecTunOutSaDiffHellmanGrp_Type = DiffHellmanGrp
_CipSecTunOutSaDiffHellmanGrp_Object = MibTableColumn
cipSecTunOutSaDiffHellmanGrp = _CipSecTunOutSaDiffHellmanGrp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1, 21),
    _CipSecTunOutSaDiffHellmanGrp_Type()
)
cipSecTunOutSaDiffHellmanGrp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunOutSaDiffHellmanGrp.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunOutSaDiffHellmanGrp.setDescription("The Diffie Hellman Group used by the outbound security association of the IPsec Phase-2 Tunnel.")
_CipSecTunOutSaEncryptAlgo_Type = EncryptAlgo
_CipSecTunOutSaEncryptAlgo_Object = MibTableColumn
cipSecTunOutSaEncryptAlgo = _CipSecTunOutSaEncryptAlgo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1, 22),
    _CipSecTunOutSaEncryptAlgo_Type()
)
cipSecTunOutSaEncryptAlgo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunOutSaEncryptAlgo.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunOutSaEncryptAlgo.setDescription("The encryption algorithm used by the outbound security association of the IPsec Phase-2 Tunnel.")
_CipSecTunOutSaAhAuthAlgo_Type = AuthAlgo
_CipSecTunOutSaAhAuthAlgo_Object = MibTableColumn
cipSecTunOutSaAhAuthAlgo = _CipSecTunOutSaAhAuthAlgo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1, 23),
    _CipSecTunOutSaAhAuthAlgo_Type()
)
cipSecTunOutSaAhAuthAlgo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunOutSaAhAuthAlgo.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunOutSaAhAuthAlgo.setDescription("The authentication algorithm used by the outbound authentication header (AH) security association of the IPsec Phase-2 Tunnel.")
_CipSecTunOutSaEspAuthAlgo_Type = AuthAlgo
_CipSecTunOutSaEspAuthAlgo_Object = MibTableColumn
cipSecTunOutSaEspAuthAlgo = _CipSecTunOutSaEspAuthAlgo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1, 24),
    _CipSecTunOutSaEspAuthAlgo_Type()
)
cipSecTunOutSaEspAuthAlgo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunOutSaEspAuthAlgo.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunOutSaEspAuthAlgo.setDescription("The authentication algorithm used by the inbound encapsulation security protocol (ESP) security association of the IPsec Phase-2 Tunnel.")
_CipSecTunOutSaCompAlgo_Type = CompAlgo
_CipSecTunOutSaCompAlgo_Object = MibTableColumn
cipSecTunOutSaCompAlgo = _CipSecTunOutSaCompAlgo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1, 25),
    _CipSecTunOutSaCompAlgo_Type()
)
cipSecTunOutSaCompAlgo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunOutSaCompAlgo.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunOutSaCompAlgo.setDescription("The compression algorithm used by the inbound security association of the IPsec Phase-2 Tunnel.")
_CipSecTunInOctets_Type = Counter32
_CipSecTunInOctets_Object = MibTableColumn
cipSecTunInOctets = _CipSecTunInOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1, 26),
    _CipSecTunInOctets_Type()
)
cipSecTunInOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunInOctets.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunInOctets.setUnits("Octets")
if mibBuilder.loadTexts:
    cipSecTunInOctets.setDescription("The total number of octets received by this IPsec Phase-2 Tunnel. This value is accumulated BEFORE determining whether or not the packet should be decompressed. See also cipSecTunInOctWraps for the number of times this counter has wrapped.")
_CipSecTunHcInOctets_Type = Counter64
_CipSecTunHcInOctets_Object = MibTableColumn
cipSecTunHcInOctets = _CipSecTunHcInOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1, 27),
    _CipSecTunHcInOctets_Type()
)
cipSecTunHcInOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHcInOctets.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHcInOctets.setUnits("Octets")
if mibBuilder.loadTexts:
    cipSecTunHcInOctets.setDescription("A high capacity count of the total number of octets received by this IPsec Phase-2 Tunnel. This value is accumulated BEFORE determining whether or not the packet should be decompressed.")
_CipSecTunInOctWraps_Type = Counter32
_CipSecTunInOctWraps_Object = MibTableColumn
cipSecTunInOctWraps = _CipSecTunInOctWraps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1, 28),
    _CipSecTunInOctWraps_Type()
)
cipSecTunInOctWraps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunInOctWraps.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunInOctWraps.setUnits("Integral units")
if mibBuilder.loadTexts:
    cipSecTunInOctWraps.setDescription("The number of times the octets received counter (cipSecTunInOctets) has wrapped.")
_CipSecTunInDecompOctets_Type = Counter32
_CipSecTunInDecompOctets_Object = MibTableColumn
cipSecTunInDecompOctets = _CipSecTunInDecompOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1, 29),
    _CipSecTunInDecompOctets_Type()
)
cipSecTunInDecompOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunInDecompOctets.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunInDecompOctets.setUnits("Octets")
if mibBuilder.loadTexts:
    cipSecTunInDecompOctets.setDescription("The total number of decompressed octets received by this IPsec Phase-2 Tunnel. This value is accumulated AFTER the packet is decompressed. If compression is not being used, this value will match the value of cipSecTunInOctets. See also cipSecTunInDecompOctWraps for the number of times this counter has wrapped.")
_CipSecTunHcInDecompOctets_Type = Counter64
_CipSecTunHcInDecompOctets_Object = MibTableColumn
cipSecTunHcInDecompOctets = _CipSecTunHcInDecompOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1, 30),
    _CipSecTunHcInDecompOctets_Type()
)
cipSecTunHcInDecompOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHcInDecompOctets.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHcInDecompOctets.setDescription("A high capacity count of the total number of decompressed octets received by this IPsec Phase-2 Tunnel. This value is accumulated AFTER the packet is decompressed. If compression is not being used, this value will match the value of cipSecTunHcInOctets.")
_CipSecTunInDecompOctWraps_Type = Counter32
_CipSecTunInDecompOctWraps_Object = MibTableColumn
cipSecTunInDecompOctWraps = _CipSecTunInDecompOctWraps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1, 31),
    _CipSecTunInDecompOctWraps_Type()
)
cipSecTunInDecompOctWraps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunInDecompOctWraps.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunInDecompOctWraps.setUnits("Integral units")
if mibBuilder.loadTexts:
    cipSecTunInDecompOctWraps.setDescription("The number of times the decompressed octets received counter (cipSecTunInDecompOctets) has wrapped.")
_CipSecTunInPkts_Type = Counter32
_CipSecTunInPkts_Object = MibTableColumn
cipSecTunInPkts = _CipSecTunInPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1, 32),
    _CipSecTunInPkts_Type()
)
cipSecTunInPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunInPkts.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunInPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    cipSecTunInPkts.setDescription("The total number of packets received by this IPsec Phase-2 Tunnel.")
_CipSecTunInDropPkts_Type = Counter32
_CipSecTunInDropPkts_Object = MibTableColumn
cipSecTunInDropPkts = _CipSecTunInDropPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1, 33),
    _CipSecTunInDropPkts_Type()
)
cipSecTunInDropPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunInDropPkts.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunInDropPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    cipSecTunInDropPkts.setDescription("The total number of packets dropped during receive processing by this IPsec Phase-2 Tunnel. This count does NOT include packets dropped due to Anti-Replay processing.")
_CipSecTunInReplayDropPkts_Type = Counter32
_CipSecTunInReplayDropPkts_Object = MibTableColumn
cipSecTunInReplayDropPkts = _CipSecTunInReplayDropPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1, 34),
    _CipSecTunInReplayDropPkts_Type()
)
cipSecTunInReplayDropPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunInReplayDropPkts.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunInReplayDropPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    cipSecTunInReplayDropPkts.setDescription("The total number of packets dropped during receive processing due to Anti-Replay processing by this IPsec Phase-2 Tunnel.")
_CipSecTunInAuths_Type = Counter32
_CipSecTunInAuths_Object = MibTableColumn
cipSecTunInAuths = _CipSecTunInAuths_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1, 35),
    _CipSecTunInAuths_Type()
)
cipSecTunInAuths.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunInAuths.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunInAuths.setUnits("Events")
if mibBuilder.loadTexts:
    cipSecTunInAuths.setDescription("The total number of inbound authentication's performed by this IPsec Phase-2 Tunnel.")
_CipSecTunInAuthFails_Type = Counter32
_CipSecTunInAuthFails_Object = MibTableColumn
cipSecTunInAuthFails = _CipSecTunInAuthFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1, 36),
    _CipSecTunInAuthFails_Type()
)
cipSecTunInAuthFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunInAuthFails.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunInAuthFails.setUnits("Failures")
if mibBuilder.loadTexts:
    cipSecTunInAuthFails.setDescription("The total number of inbound authentication's which ended in failure by this IPsec Phase-2 Tunnel .")
_CipSecTunInDecrypts_Type = Counter32
_CipSecTunInDecrypts_Object = MibTableColumn
cipSecTunInDecrypts = _CipSecTunInDecrypts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1, 37),
    _CipSecTunInDecrypts_Type()
)
cipSecTunInDecrypts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunInDecrypts.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunInDecrypts.setUnits("Packets")
if mibBuilder.loadTexts:
    cipSecTunInDecrypts.setDescription("The total number of inbound decryption's performed by this IPsec Phase-2 Tunnel.")
_CipSecTunInDecryptFails_Type = Counter32
_CipSecTunInDecryptFails_Object = MibTableColumn
cipSecTunInDecryptFails = _CipSecTunInDecryptFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1, 38),
    _CipSecTunInDecryptFails_Type()
)
cipSecTunInDecryptFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunInDecryptFails.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunInDecryptFails.setUnits("Failures")
if mibBuilder.loadTexts:
    cipSecTunInDecryptFails.setDescription("The total number of inbound decryption's which ended in failure by this IPsec Phase-2 Tunnel.")
_CipSecTunOutOctets_Type = Counter32
_CipSecTunOutOctets_Object = MibTableColumn
cipSecTunOutOctets = _CipSecTunOutOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1, 39),
    _CipSecTunOutOctets_Type()
)
cipSecTunOutOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunOutOctets.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunOutOctets.setUnits("Octets")
if mibBuilder.loadTexts:
    cipSecTunOutOctets.setDescription("The total number of octets sent by this IPsec Phase-2 Tunnel. This value is accumulated AFTER determining whether or not the packet should be compressed. See also cipSecTunOutOctWraps for the number of times this counter has wrapped.")
_CipSecTunHcOutOctets_Type = Counter64
_CipSecTunHcOutOctets_Object = MibTableColumn
cipSecTunHcOutOctets = _CipSecTunHcOutOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1, 40),
    _CipSecTunHcOutOctets_Type()
)
cipSecTunHcOutOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHcOutOctets.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHcOutOctets.setDescription("A high capacity count of the total number of octets sent by this IPsec Phase-2 Tunnel. This value is accumulated AFTER determining whether or not the packet should be compressed.")
_CipSecTunOutOctWraps_Type = Counter32
_CipSecTunOutOctWraps_Object = MibTableColumn
cipSecTunOutOctWraps = _CipSecTunOutOctWraps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1, 41),
    _CipSecTunOutOctWraps_Type()
)
cipSecTunOutOctWraps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunOutOctWraps.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunOutOctWraps.setUnits("Integral units")
if mibBuilder.loadTexts:
    cipSecTunOutOctWraps.setDescription("The number of times the out octets counter (cipSecTunOutOctets) has wrapped.")
_CipSecTunOutUncompOctets_Type = Counter32
_CipSecTunOutUncompOctets_Object = MibTableColumn
cipSecTunOutUncompOctets = _CipSecTunOutUncompOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1, 42),
    _CipSecTunOutUncompOctets_Type()
)
cipSecTunOutUncompOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunOutUncompOctets.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunOutUncompOctets.setUnits("Octets")
if mibBuilder.loadTexts:
    cipSecTunOutUncompOctets.setDescription("The total number of uncompressed octets sent by this IPsec Phase-2 Tunnel. This value is accumulated BEFORE the packet is compressed. If compression is not being used, this value will match the value of cipSecTunOutOctets. See also cipSecTunOutDecompOctWraps for the number of times this counter has wrapped.")
_CipSecTunHcOutUncompOctets_Type = Counter64
_CipSecTunHcOutUncompOctets_Object = MibTableColumn
cipSecTunHcOutUncompOctets = _CipSecTunHcOutUncompOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1, 43),
    _CipSecTunHcOutUncompOctets_Type()
)
cipSecTunHcOutUncompOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHcOutUncompOctets.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHcOutUncompOctets.setDescription("A high capacity count of the total number of uncompressed octets sent by this IPsec Phase-2 Tunnel. This value is accumulated BEFORE the packet is compressed. If compression is not being used, this value will match the value of cipSecTunHcOutOctets.")
_CipSecTunOutUncompOctWraps_Type = Counter32
_CipSecTunOutUncompOctWraps_Object = MibTableColumn
cipSecTunOutUncompOctWraps = _CipSecTunOutUncompOctWraps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1, 44),
    _CipSecTunOutUncompOctWraps_Type()
)
cipSecTunOutUncompOctWraps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunOutUncompOctWraps.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunOutUncompOctWraps.setUnits("Integral units")
if mibBuilder.loadTexts:
    cipSecTunOutUncompOctWraps.setDescription("The number of times the uncompressed octets sent counter (cipSecTunOutUncompOctets) has wrapped.")
_CipSecTunOutPkts_Type = Counter32
_CipSecTunOutPkts_Object = MibTableColumn
cipSecTunOutPkts = _CipSecTunOutPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1, 45),
    _CipSecTunOutPkts_Type()
)
cipSecTunOutPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunOutPkts.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunOutPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    cipSecTunOutPkts.setDescription("The total number of packets sent by this IPsec Phase-2 Tunnel.")
_CipSecTunOutDropPkts_Type = Counter32
_CipSecTunOutDropPkts_Object = MibTableColumn
cipSecTunOutDropPkts = _CipSecTunOutDropPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1, 46),
    _CipSecTunOutDropPkts_Type()
)
cipSecTunOutDropPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunOutDropPkts.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunOutDropPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    cipSecTunOutDropPkts.setDescription("The total number of packets dropped during send processing by this IPsec Phase-2 Tunnel.")
_CipSecTunOutAuths_Type = Counter32
_CipSecTunOutAuths_Object = MibTableColumn
cipSecTunOutAuths = _CipSecTunOutAuths_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1, 47),
    _CipSecTunOutAuths_Type()
)
cipSecTunOutAuths.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunOutAuths.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunOutAuths.setUnits("Events")
if mibBuilder.loadTexts:
    cipSecTunOutAuths.setDescription("The total number of outbound authentication's performed by this IPsec Phase-2 Tunnel.")
_CipSecTunOutAuthFails_Type = Counter32
_CipSecTunOutAuthFails_Object = MibTableColumn
cipSecTunOutAuthFails = _CipSecTunOutAuthFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1, 48),
    _CipSecTunOutAuthFails_Type()
)
cipSecTunOutAuthFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunOutAuthFails.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunOutAuthFails.setUnits("Failures")
if mibBuilder.loadTexts:
    cipSecTunOutAuthFails.setDescription("The total number of outbound authentication's which ended in failure by this IPsec Phase-2 Tunnel.")
_CipSecTunOutEncrypts_Type = Counter32
_CipSecTunOutEncrypts_Object = MibTableColumn
cipSecTunOutEncrypts = _CipSecTunOutEncrypts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1, 49),
    _CipSecTunOutEncrypts_Type()
)
cipSecTunOutEncrypts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunOutEncrypts.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunOutEncrypts.setUnits("Packets")
if mibBuilder.loadTexts:
    cipSecTunOutEncrypts.setDescription("The total number of outbound encryption's performed by this IPsec Phase-2 Tunnel.")
_CipSecTunOutEncryptFails_Type = Counter32
_CipSecTunOutEncryptFails_Object = MibTableColumn
cipSecTunOutEncryptFails = _CipSecTunOutEncryptFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1, 50),
    _CipSecTunOutEncryptFails_Type()
)
cipSecTunOutEncryptFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunOutEncryptFails.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunOutEncryptFails.setUnits("Failures")
if mibBuilder.loadTexts:
    cipSecTunOutEncryptFails.setDescription("The total number of outbound encryption's which ended in failure by this IPsec Phase-2 Tunnel.")
_CipSecTunStatus_Type = TunnelStatus
_CipSecTunStatus_Object = MibTableColumn
cipSecTunStatus = _CipSecTunStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 2, 1, 51),
    _CipSecTunStatus_Type()
)
cipSecTunStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cipSecTunStatus.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunStatus.setDescription("The status of the MIB table row. This object can be used to bring the tunnel down by setting value of this object to destroy(2). When the value is set to destroy(2), the SA bundle is destroyed and this row is deleted from this table. When this MIB value is queried, the value of active(1) is always returned, if the instance exists. This object cannot be used to create a MIB table row.")
_CipSecEndPtTable_Object = MibTable
cipSecEndPtTable = _CipSecEndPtTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 3)
)
if mibBuilder.loadTexts:
    cipSecEndPtTable.setStatus("current")
if mibBuilder.loadTexts:
    cipSecEndPtTable.setDescription("The IPsec Phase-2 Tunnel Endpoint Table. This table contains an entry for each active endpoint associated with an IPsec Phase-2 Tunnel.")
_CipSecEndPtEntry_Object = MibTableRow
cipSecEndPtEntry = _CipSecEndPtEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 3, 1)
)
cipSecEndPtEntry.setIndexNames(
    (0, "CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunIndex"),
    (0, "CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecEndPtIndex"),
)
if mibBuilder.loadTexts:
    cipSecEndPtEntry.setStatus("current")
if mibBuilder.loadTexts:
    cipSecEndPtEntry.setDescription("An IPsec Phase-2 Tunnel Endpoint entry.")


class _CipSecEndPtIndex_Type(Integer32):
    """Custom type cipSecEndPtIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CipSecEndPtIndex_Type.__name__ = "Integer32"
_CipSecEndPtIndex_Object = MibTableColumn
cipSecEndPtIndex = _CipSecEndPtIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 3, 1, 1),
    _CipSecEndPtIndex_Type()
)
cipSecEndPtIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cipSecEndPtIndex.setStatus("current")
if mibBuilder.loadTexts:
    cipSecEndPtIndex.setDescription("The number of the Endpoint associated with the IPsec Phase-2 Tunnel Table. The value of this index is a number which begins at one and is incremented with each Endpoint associated with an IPsec Phase-2 Tunnel. The value of this object will wrap at 2,147,483,647.")
_CipSecEndPtLocalName_Type = DisplayString
_CipSecEndPtLocalName_Object = MibTableColumn
cipSecEndPtLocalName = _CipSecEndPtLocalName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 3, 1, 2),
    _CipSecEndPtLocalName_Type()
)
cipSecEndPtLocalName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecEndPtLocalName.setStatus("current")
if mibBuilder.loadTexts:
    cipSecEndPtLocalName.setDescription("The DNS name of the local Endpoint.")
_CipSecEndPtLocalType_Type = EndPtType
_CipSecEndPtLocalType_Object = MibTableColumn
cipSecEndPtLocalType = _CipSecEndPtLocalType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 3, 1, 3),
    _CipSecEndPtLocalType_Type()
)
cipSecEndPtLocalType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecEndPtLocalType.setStatus("current")
if mibBuilder.loadTexts:
    cipSecEndPtLocalType.setDescription("The type of identity for the local Endpoint. Possible values are: 1) a single IP address, or 2) an IP address range, or 3) an IP subnet.")
_CipSecEndPtLocalAddr1_Type = IPSIpAddress
_CipSecEndPtLocalAddr1_Object = MibTableColumn
cipSecEndPtLocalAddr1 = _CipSecEndPtLocalAddr1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 3, 1, 4),
    _CipSecEndPtLocalAddr1_Type()
)
cipSecEndPtLocalAddr1.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecEndPtLocalAddr1.setStatus("current")
if mibBuilder.loadTexts:
    cipSecEndPtLocalAddr1.setDescription("The local Endpoint's first IP address specification. If the local Endpoint type is single IP address, then this is the value of the IP address. If the local Endpoint type is IP subnet, then this is the value of the subnet. If the local Endpoint type is IP address range, then this is the value of beginning IP address of the range.")
_CipSecEndPtLocalAddr2_Type = IPSIpAddress
_CipSecEndPtLocalAddr2_Object = MibTableColumn
cipSecEndPtLocalAddr2 = _CipSecEndPtLocalAddr2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 3, 1, 5),
    _CipSecEndPtLocalAddr2_Type()
)
cipSecEndPtLocalAddr2.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecEndPtLocalAddr2.setStatus("current")
if mibBuilder.loadTexts:
    cipSecEndPtLocalAddr2.setDescription("The local Endpoint's second IP address specification. If the local Endpoint type is single IP address, then this is the value of the IP address. If the local Endpoint type is IP subnet, then this is the value of the subnet mask. If the local Endpoint type is IP address range, then this is the value of ending IP address of the range.")


class _CipSecEndPtLocalProtocol_Type(Integer32):
    """Custom type cipSecEndPtLocalProtocol based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CipSecEndPtLocalProtocol_Type.__name__ = "Integer32"
_CipSecEndPtLocalProtocol_Object = MibTableColumn
cipSecEndPtLocalProtocol = _CipSecEndPtLocalProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 3, 1, 6),
    _CipSecEndPtLocalProtocol_Type()
)
cipSecEndPtLocalProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecEndPtLocalProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cipSecEndPtLocalProtocol.setDescription("The protocol number of the local Endpoint's traffic.")


class _CipSecEndPtLocalPort_Type(Integer32):
    """Custom type cipSecEndPtLocalPort based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CipSecEndPtLocalPort_Type.__name__ = "Integer32"
_CipSecEndPtLocalPort_Object = MibTableColumn
cipSecEndPtLocalPort = _CipSecEndPtLocalPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 3, 1, 7),
    _CipSecEndPtLocalPort_Type()
)
cipSecEndPtLocalPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecEndPtLocalPort.setStatus("current")
if mibBuilder.loadTexts:
    cipSecEndPtLocalPort.setDescription("The port number of the local Endpoint's traffic.")
_CipSecEndPtRemoteName_Type = DisplayString
_CipSecEndPtRemoteName_Object = MibTableColumn
cipSecEndPtRemoteName = _CipSecEndPtRemoteName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 3, 1, 8),
    _CipSecEndPtRemoteName_Type()
)
cipSecEndPtRemoteName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecEndPtRemoteName.setStatus("current")
if mibBuilder.loadTexts:
    cipSecEndPtRemoteName.setDescription("The DNS name of the remote Endpoint.")
_CipSecEndPtRemoteType_Type = EndPtType
_CipSecEndPtRemoteType_Object = MibTableColumn
cipSecEndPtRemoteType = _CipSecEndPtRemoteType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 3, 1, 9),
    _CipSecEndPtRemoteType_Type()
)
cipSecEndPtRemoteType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecEndPtRemoteType.setStatus("current")
if mibBuilder.loadTexts:
    cipSecEndPtRemoteType.setDescription("The type of identity for the remote Endpoint. Possible values are: 1) a single IP address, or 2) an IP address range, or 3) an IP subnet.")
_CipSecEndPtRemoteAddr1_Type = IPSIpAddress
_CipSecEndPtRemoteAddr1_Object = MibTableColumn
cipSecEndPtRemoteAddr1 = _CipSecEndPtRemoteAddr1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 3, 1, 10),
    _CipSecEndPtRemoteAddr1_Type()
)
cipSecEndPtRemoteAddr1.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecEndPtRemoteAddr1.setStatus("current")
if mibBuilder.loadTexts:
    cipSecEndPtRemoteAddr1.setDescription("The remote Endpoint's first IP address specification. If the remote Endpoint type is single IP address, then this is the value of the IP address. If the remote Endpoint type is IP subnet, then this is the value of the subnet. If the remote Endpoint type is IP address range, then this is the value of beginning IP address of the range.")
_CipSecEndPtRemoteAddr2_Type = IPSIpAddress
_CipSecEndPtRemoteAddr2_Object = MibTableColumn
cipSecEndPtRemoteAddr2 = _CipSecEndPtRemoteAddr2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 3, 1, 11),
    _CipSecEndPtRemoteAddr2_Type()
)
cipSecEndPtRemoteAddr2.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecEndPtRemoteAddr2.setStatus("current")
if mibBuilder.loadTexts:
    cipSecEndPtRemoteAddr2.setDescription("The remote Endpoint's second IP address specification. If the remote Endpoint type is single IP address, then this is the value of the IP address. If the remote Endpoint type is IP subnet, then this is the value of the subnet mask. If the remote Endpoint type is IP address range, then this is the value of ending IP address of the range.")


class _CipSecEndPtRemoteProtocol_Type(Integer32):
    """Custom type cipSecEndPtRemoteProtocol based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CipSecEndPtRemoteProtocol_Type.__name__ = "Integer32"
_CipSecEndPtRemoteProtocol_Object = MibTableColumn
cipSecEndPtRemoteProtocol = _CipSecEndPtRemoteProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 3, 1, 12),
    _CipSecEndPtRemoteProtocol_Type()
)
cipSecEndPtRemoteProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecEndPtRemoteProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cipSecEndPtRemoteProtocol.setDescription("The protocol number of the remote Endpoint's traffic.")


class _CipSecEndPtRemotePort_Type(Integer32):
    """Custom type cipSecEndPtRemotePort based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CipSecEndPtRemotePort_Type.__name__ = "Integer32"
_CipSecEndPtRemotePort_Object = MibTableColumn
cipSecEndPtRemotePort = _CipSecEndPtRemotePort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 3, 1, 13),
    _CipSecEndPtRemotePort_Type()
)
cipSecEndPtRemotePort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecEndPtRemotePort.setStatus("current")
if mibBuilder.loadTexts:
    cipSecEndPtRemotePort.setDescription("The port number of the remote Endpoint's traffic.")
_CipSecSpiTable_Object = MibTable
cipSecSpiTable = _CipSecSpiTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 4)
)
if mibBuilder.loadTexts:
    cipSecSpiTable.setStatus("current")
if mibBuilder.loadTexts:
    cipSecSpiTable.setDescription("The IPsec Phase-2 Security Protection Index Table. This table contains an entry for each active and expiring security association.")
_CipSecSpiEntry_Object = MibTableRow
cipSecSpiEntry = _CipSecSpiEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 4, 1)
)
cipSecSpiEntry.setIndexNames(
    (0, "CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunIndex"),
    (0, "CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecSpiIndex"),
)
if mibBuilder.loadTexts:
    cipSecSpiEntry.setStatus("current")
if mibBuilder.loadTexts:
    cipSecSpiEntry.setDescription("Each entry contains the attributes associated with active and expiring IPsec Phase-2 security associations.")


class _CipSecSpiIndex_Type(Integer32):
    """Custom type cipSecSpiIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CipSecSpiIndex_Type.__name__ = "Integer32"
_CipSecSpiIndex_Object = MibTableColumn
cipSecSpiIndex = _CipSecSpiIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 4, 1, 1),
    _CipSecSpiIndex_Type()
)
cipSecSpiIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cipSecSpiIndex.setStatus("current")
if mibBuilder.loadTexts:
    cipSecSpiIndex.setDescription("The number of the SPI associated with the Phase-2 Tunnel Table. The value of this index is a number which begins at one and is incremented with each SPI associated with an IPsec Phase-2 Tunnel. The value of this object will wrap at 2,147,483,647.")


class _CipSecSpiDirection_Type(Integer32):
    """Custom type cipSecSpiDirection based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("in", 1),
          ("out", 2))
    )


_CipSecSpiDirection_Type.__name__ = "Integer32"
_CipSecSpiDirection_Object = MibTableColumn
cipSecSpiDirection = _CipSecSpiDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 4, 1, 2),
    _CipSecSpiDirection_Type()
)
cipSecSpiDirection.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecSpiDirection.setStatus("current")
if mibBuilder.loadTexts:
    cipSecSpiDirection.setDescription("The direction of the SPI.")


class _CipSecSpiValue_Type(Unsigned32):
    """Custom type cipSecSpiValue based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CipSecSpiValue_Type.__name__ = "Unsigned32"
_CipSecSpiValue_Object = MibTableColumn
cipSecSpiValue = _CipSecSpiValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 4, 1, 3),
    _CipSecSpiValue_Type()
)
cipSecSpiValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecSpiValue.setStatus("current")
if mibBuilder.loadTexts:
    cipSecSpiValue.setDescription("The value of the SPI.")


class _CipSecSpiProtocol_Type(Integer32):
    """Custom type cipSecSpiProtocol based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("ah", 1),
          ("esp", 2),
          ("ipcomp", 3))
    )


_CipSecSpiProtocol_Type.__name__ = "Integer32"
_CipSecSpiProtocol_Object = MibTableColumn
cipSecSpiProtocol = _CipSecSpiProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 4, 1, 4),
    _CipSecSpiProtocol_Type()
)
cipSecSpiProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecSpiProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cipSecSpiProtocol.setDescription("The protocol of the SPI.")


class _CipSecSpiStatus_Type(Integer32):
    """Custom type cipSecSpiStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("active", 1),
          ("expiring", 2))
    )


_CipSecSpiStatus_Type.__name__ = "Integer32"
_CipSecSpiStatus_Object = MibTableColumn
cipSecSpiStatus = _CipSecSpiStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 4, 1, 5),
    _CipSecSpiStatus_Type()
)
cipSecSpiStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecSpiStatus.setStatus("current")
if mibBuilder.loadTexts:
    cipSecSpiStatus.setDescription("The status of the SPI.")
_CipSecPhase2GWStatsTable_Object = MibTable
cipSecPhase2GWStatsTable = _CipSecPhase2GWStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 5)
)
if mibBuilder.loadTexts:
    cipSecPhase2GWStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cipSecPhase2GWStatsTable.setDescription("Phase-2 IPsec stats information is included in this table. Each entry is related to a specific gateway which is identified by 'cmgwIndex'")
_CipSecPhase2GWStatsEntry_Object = MibTableRow
cipSecPhase2GWStatsEntry = _CipSecPhase2GWStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 5, 1)
)
cipSecPhase2GWStatsEntry.setIndexNames(
    (0, "CISCO-MEDIA-GATEWAY-MIB", "cmgwIndex"),
)
if mibBuilder.loadTexts:
    cipSecPhase2GWStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cipSecPhase2GWStatsEntry.setDescription("Each entry contains the attributes of an Phase-2 IPsec stats information for the related gateway. There is only one entry for each gateway. The entry is created when a gateway up and cannot be deleted.")
_CipSecPhase2GWActiveTunnels_Type = Gauge32
_CipSecPhase2GWActiveTunnels_Object = MibTableColumn
cipSecPhase2GWActiveTunnels = _CipSecPhase2GWActiveTunnels_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 5, 1, 1),
    _CipSecPhase2GWActiveTunnels_Type()
)
cipSecPhase2GWActiveTunnels.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecPhase2GWActiveTunnels.setStatus("current")
if mibBuilder.loadTexts:
    cipSecPhase2GWActiveTunnels.setDescription("The total number of currently active IPsec Phase-2 Tunnels.")
_CipSecPhase2GWPreviousTunnels_Type = Counter32
_CipSecPhase2GWPreviousTunnels_Object = MibTableColumn
cipSecPhase2GWPreviousTunnels = _CipSecPhase2GWPreviousTunnels_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 5, 1, 2),
    _CipSecPhase2GWPreviousTunnels_Type()
)
cipSecPhase2GWPreviousTunnels.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecPhase2GWPreviousTunnels.setStatus("current")
if mibBuilder.loadTexts:
    cipSecPhase2GWPreviousTunnels.setUnits("Phase-2 Tunnels")
if mibBuilder.loadTexts:
    cipSecPhase2GWPreviousTunnels.setDescription("The total number of previously active IPsec Phase-2 Tunnels.")
_CipSecPhase2GWInOctets_Type = Counter32
_CipSecPhase2GWInOctets_Object = MibTableColumn
cipSecPhase2GWInOctets = _CipSecPhase2GWInOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 5, 1, 3),
    _CipSecPhase2GWInOctets_Type()
)
cipSecPhase2GWInOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecPhase2GWInOctets.setStatus("current")
if mibBuilder.loadTexts:
    cipSecPhase2GWInOctets.setUnits("Octets")
if mibBuilder.loadTexts:
    cipSecPhase2GWInOctets.setDescription("The total number of octets received by all current and previous IPsec Phase-2 Tunnels. This value is accumulated BEFORE determining whether or not the packet should be decompressed. See also cipSecGlobalInOctWraps for the number of times this counter has wrapped.")
_CipSecPhase2GWInOctWraps_Type = Counter32
_CipSecPhase2GWInOctWraps_Object = MibTableColumn
cipSecPhase2GWInOctWraps = _CipSecPhase2GWInOctWraps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 5, 1, 4),
    _CipSecPhase2GWInOctWraps_Type()
)
cipSecPhase2GWInOctWraps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecPhase2GWInOctWraps.setStatus("current")
if mibBuilder.loadTexts:
    cipSecPhase2GWInOctWraps.setUnits("Integral units")
if mibBuilder.loadTexts:
    cipSecPhase2GWInOctWraps.setDescription("The number of times the global octets received counter (cipSecGlobalInOctets) has wrapped.")
_CipSecPhase2GWInDecompOctets_Type = Counter32
_CipSecPhase2GWInDecompOctets_Object = MibTableColumn
cipSecPhase2GWInDecompOctets = _CipSecPhase2GWInDecompOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 5, 1, 5),
    _CipSecPhase2GWInDecompOctets_Type()
)
cipSecPhase2GWInDecompOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecPhase2GWInDecompOctets.setStatus("current")
if mibBuilder.loadTexts:
    cipSecPhase2GWInDecompOctets.setUnits("Octets")
if mibBuilder.loadTexts:
    cipSecPhase2GWInDecompOctets.setDescription("The total number of decompressed octets received by all current and previous IPsec Phase-2 Tunnels. This value is accumulated AFTER the packet is decompressed. If compression is not being used, this value will match the value of cipSecGlobalInOctets. See also cipSecGlobalInDecompOctWraps for the number of times this counter has wrapped.")
_CipSecPhase2GWInDecompOctWraps_Type = Counter32
_CipSecPhase2GWInDecompOctWraps_Object = MibTableColumn
cipSecPhase2GWInDecompOctWraps = _CipSecPhase2GWInDecompOctWraps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 5, 1, 6),
    _CipSecPhase2GWInDecompOctWraps_Type()
)
cipSecPhase2GWInDecompOctWraps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecPhase2GWInDecompOctWraps.setStatus("current")
if mibBuilder.loadTexts:
    cipSecPhase2GWInDecompOctWraps.setUnits("Integral units")
if mibBuilder.loadTexts:
    cipSecPhase2GWInDecompOctWraps.setDescription("The number of times the global decompressed octets received counter (cipSecGlobalInDecompOctets) has wrapped.")
_CipSecPhase2GWInPkts_Type = Counter32
_CipSecPhase2GWInPkts_Object = MibTableColumn
cipSecPhase2GWInPkts = _CipSecPhase2GWInPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 5, 1, 7),
    _CipSecPhase2GWInPkts_Type()
)
cipSecPhase2GWInPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecPhase2GWInPkts.setStatus("current")
if mibBuilder.loadTexts:
    cipSecPhase2GWInPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    cipSecPhase2GWInPkts.setDescription("The total number of packets received by all current and previous IPsec Phase-2 Tunnels.")
_CipSecPhase2GWInDrops_Type = Counter32
_CipSecPhase2GWInDrops_Object = MibTableColumn
cipSecPhase2GWInDrops = _CipSecPhase2GWInDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 5, 1, 8),
    _CipSecPhase2GWInDrops_Type()
)
cipSecPhase2GWInDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecPhase2GWInDrops.setStatus("current")
if mibBuilder.loadTexts:
    cipSecPhase2GWInDrops.setUnits("Packets")
if mibBuilder.loadTexts:
    cipSecPhase2GWInDrops.setDescription("The total number of packets dropped during receive processing by all current and previous IPsec Phase-2 Tunnels. This count does NOT include packets dropped due to Anti-Replay processing.")
_CipSecPhase2GWInReplayDrops_Type = Counter32
_CipSecPhase2GWInReplayDrops_Object = MibTableColumn
cipSecPhase2GWInReplayDrops = _CipSecPhase2GWInReplayDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 5, 1, 9),
    _CipSecPhase2GWInReplayDrops_Type()
)
cipSecPhase2GWInReplayDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecPhase2GWInReplayDrops.setStatus("current")
if mibBuilder.loadTexts:
    cipSecPhase2GWInReplayDrops.setUnits("Packets")
if mibBuilder.loadTexts:
    cipSecPhase2GWInReplayDrops.setDescription("The total number of packets dropped during receive processing due to Anti-Replay processing by all current and previous IPsec Phase-2 Tunnels.")
_CipSecPhase2GWInAuths_Type = Counter32
_CipSecPhase2GWInAuths_Object = MibTableColumn
cipSecPhase2GWInAuths = _CipSecPhase2GWInAuths_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 5, 1, 10),
    _CipSecPhase2GWInAuths_Type()
)
cipSecPhase2GWInAuths.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecPhase2GWInAuths.setStatus("current")
if mibBuilder.loadTexts:
    cipSecPhase2GWInAuths.setUnits("Events")
if mibBuilder.loadTexts:
    cipSecPhase2GWInAuths.setDescription("The total number of inbound authentication's performed by all current and previous IPsec Phase-2 Tunnels.")
_CipSecPhase2GWInAuthFails_Type = Counter32
_CipSecPhase2GWInAuthFails_Object = MibTableColumn
cipSecPhase2GWInAuthFails = _CipSecPhase2GWInAuthFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 5, 1, 11),
    _CipSecPhase2GWInAuthFails_Type()
)
cipSecPhase2GWInAuthFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecPhase2GWInAuthFails.setStatus("current")
if mibBuilder.loadTexts:
    cipSecPhase2GWInAuthFails.setUnits("Failures")
if mibBuilder.loadTexts:
    cipSecPhase2GWInAuthFails.setDescription("The total number of inbound authentication's which ended in failure by all current and previous IPsec Phase-2 Tunnels.")
_CipSecPhase2GWInDecrypts_Type = Counter32
_CipSecPhase2GWInDecrypts_Object = MibTableColumn
cipSecPhase2GWInDecrypts = _CipSecPhase2GWInDecrypts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 5, 1, 12),
    _CipSecPhase2GWInDecrypts_Type()
)
cipSecPhase2GWInDecrypts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecPhase2GWInDecrypts.setStatus("current")
if mibBuilder.loadTexts:
    cipSecPhase2GWInDecrypts.setUnits("Packets")
if mibBuilder.loadTexts:
    cipSecPhase2GWInDecrypts.setDescription("The total number of inbound decryption's performed by all current and previous IPsec Phase-2 Tunnels.")
_CipSecPhase2GWInDecryptFails_Type = Counter32
_CipSecPhase2GWInDecryptFails_Object = MibTableColumn
cipSecPhase2GWInDecryptFails = _CipSecPhase2GWInDecryptFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 5, 1, 13),
    _CipSecPhase2GWInDecryptFails_Type()
)
cipSecPhase2GWInDecryptFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecPhase2GWInDecryptFails.setStatus("current")
if mibBuilder.loadTexts:
    cipSecPhase2GWInDecryptFails.setUnits("Packets")
if mibBuilder.loadTexts:
    cipSecPhase2GWInDecryptFails.setDescription("The total number of inbound decryption's which ended in failure by all current and previous IPsec Phase-2 Tunnels.")
_CipSecPhase2GWOutOctets_Type = Counter32
_CipSecPhase2GWOutOctets_Object = MibTableColumn
cipSecPhase2GWOutOctets = _CipSecPhase2GWOutOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 5, 1, 14),
    _CipSecPhase2GWOutOctets_Type()
)
cipSecPhase2GWOutOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecPhase2GWOutOctets.setStatus("current")
if mibBuilder.loadTexts:
    cipSecPhase2GWOutOctets.setUnits("Octets")
if mibBuilder.loadTexts:
    cipSecPhase2GWOutOctets.setDescription("The total number of octets sent by all current and previous IPsec Phase-2 Tunnels. This value is accumulated AFTER determining whether or not the packet should be compressed. See also cipSecGlobalOutOctWraps for the number of times this counter has wrapped.")
_CipSecPhase2GWOutOctWraps_Type = Counter32
_CipSecPhase2GWOutOctWraps_Object = MibTableColumn
cipSecPhase2GWOutOctWraps = _CipSecPhase2GWOutOctWraps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 5, 1, 15),
    _CipSecPhase2GWOutOctWraps_Type()
)
cipSecPhase2GWOutOctWraps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecPhase2GWOutOctWraps.setStatus("current")
if mibBuilder.loadTexts:
    cipSecPhase2GWOutOctWraps.setUnits("Integral units")
if mibBuilder.loadTexts:
    cipSecPhase2GWOutOctWraps.setDescription("The number of times the global octets sent counter (cipSecGlobalOutOctets) has wrapped.")
_CipSecPhase2GWOutUncompOctets_Type = Counter32
_CipSecPhase2GWOutUncompOctets_Object = MibTableColumn
cipSecPhase2GWOutUncompOctets = _CipSecPhase2GWOutUncompOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 5, 1, 16),
    _CipSecPhase2GWOutUncompOctets_Type()
)
cipSecPhase2GWOutUncompOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecPhase2GWOutUncompOctets.setStatus("current")
if mibBuilder.loadTexts:
    cipSecPhase2GWOutUncompOctets.setUnits("Octets")
if mibBuilder.loadTexts:
    cipSecPhase2GWOutUncompOctets.setDescription("The total number of uncompressed octets sent by all current and previous IPsec Phase-2 Tunnels. This value is accumulated BEFORE the packet is compressed. If compression is not being used, this value will match the value of cipSecGlobalOutOctets. See also cipSecGlobalOutDecompOctWraps for the number of times this counter has wrapped.")
_CipSecPhase2GWOutUncompOctWraps_Type = Counter32
_CipSecPhase2GWOutUncompOctWraps_Object = MibTableColumn
cipSecPhase2GWOutUncompOctWraps = _CipSecPhase2GWOutUncompOctWraps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 5, 1, 17),
    _CipSecPhase2GWOutUncompOctWraps_Type()
)
cipSecPhase2GWOutUncompOctWraps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecPhase2GWOutUncompOctWraps.setStatus("current")
if mibBuilder.loadTexts:
    cipSecPhase2GWOutUncompOctWraps.setUnits("Integral units")
if mibBuilder.loadTexts:
    cipSecPhase2GWOutUncompOctWraps.setDescription("The number of times the global uncompressed octets sent counter (cipSecGlobalOutUncompOctets) has wrapped.")
_CipSecPhase2GWOutPkts_Type = Counter32
_CipSecPhase2GWOutPkts_Object = MibTableColumn
cipSecPhase2GWOutPkts = _CipSecPhase2GWOutPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 5, 1, 18),
    _CipSecPhase2GWOutPkts_Type()
)
cipSecPhase2GWOutPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecPhase2GWOutPkts.setStatus("current")
if mibBuilder.loadTexts:
    cipSecPhase2GWOutPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    cipSecPhase2GWOutPkts.setDescription("The total number of packets sent by all current and previous IPsec Phase-2 Tunnels.")
_CipSecPhase2GWOutDrops_Type = Counter32
_CipSecPhase2GWOutDrops_Object = MibTableColumn
cipSecPhase2GWOutDrops = _CipSecPhase2GWOutDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 5, 1, 19),
    _CipSecPhase2GWOutDrops_Type()
)
cipSecPhase2GWOutDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecPhase2GWOutDrops.setStatus("current")
if mibBuilder.loadTexts:
    cipSecPhase2GWOutDrops.setUnits("Packets")
if mibBuilder.loadTexts:
    cipSecPhase2GWOutDrops.setDescription("The total number of packets dropped during send processing by all current and previous IPsec Phase-2 Tunnels.")
_CipSecPhase2GWOutAuths_Type = Counter32
_CipSecPhase2GWOutAuths_Object = MibTableColumn
cipSecPhase2GWOutAuths = _CipSecPhase2GWOutAuths_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 5, 1, 20),
    _CipSecPhase2GWOutAuths_Type()
)
cipSecPhase2GWOutAuths.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecPhase2GWOutAuths.setStatus("current")
if mibBuilder.loadTexts:
    cipSecPhase2GWOutAuths.setUnits("Events")
if mibBuilder.loadTexts:
    cipSecPhase2GWOutAuths.setDescription("The total number of outbound authentication's performed by all current and previous IPsec Phase-2 Tunnels.")
_CipSecPhase2GWOutAuthFails_Type = Counter32
_CipSecPhase2GWOutAuthFails_Object = MibTableColumn
cipSecPhase2GWOutAuthFails = _CipSecPhase2GWOutAuthFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 5, 1, 21),
    _CipSecPhase2GWOutAuthFails_Type()
)
cipSecPhase2GWOutAuthFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecPhase2GWOutAuthFails.setStatus("current")
if mibBuilder.loadTexts:
    cipSecPhase2GWOutAuthFails.setUnits("Failures")
if mibBuilder.loadTexts:
    cipSecPhase2GWOutAuthFails.setDescription("The total number of outbound authentication's which ended in failure by all current and previous IPsec Phase-2 Tunnels.")
_CipSecPhase2GWOutEncrypts_Type = Counter32
_CipSecPhase2GWOutEncrypts_Object = MibTableColumn
cipSecPhase2GWOutEncrypts = _CipSecPhase2GWOutEncrypts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 5, 1, 22),
    _CipSecPhase2GWOutEncrypts_Type()
)
cipSecPhase2GWOutEncrypts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecPhase2GWOutEncrypts.setStatus("current")
if mibBuilder.loadTexts:
    cipSecPhase2GWOutEncrypts.setUnits("Packets")
if mibBuilder.loadTexts:
    cipSecPhase2GWOutEncrypts.setDescription("The total number of outbound encryption's performed by all current and previous IPsec Phase-2 Tunnels.")
_CipSecPhase2GWOutEncryptFails_Type = Counter32
_CipSecPhase2GWOutEncryptFails_Object = MibTableColumn
cipSecPhase2GWOutEncryptFails = _CipSecPhase2GWOutEncryptFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 5, 1, 23),
    _CipSecPhase2GWOutEncryptFails_Type()
)
cipSecPhase2GWOutEncryptFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecPhase2GWOutEncryptFails.setStatus("current")
if mibBuilder.loadTexts:
    cipSecPhase2GWOutEncryptFails.setUnits("Failures")
if mibBuilder.loadTexts:
    cipSecPhase2GWOutEncryptFails.setDescription("The total number of outbound encryption's which ended in failure by all current and previous IPsec Phase-2 Tunnels.")
_CipSecPhase2GWProtocolUseFails_Type = Counter32
_CipSecPhase2GWProtocolUseFails_Object = MibTableColumn
cipSecPhase2GWProtocolUseFails = _CipSecPhase2GWProtocolUseFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 5, 1, 24),
    _CipSecPhase2GWProtocolUseFails_Type()
)
cipSecPhase2GWProtocolUseFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecPhase2GWProtocolUseFails.setStatus("current")
if mibBuilder.loadTexts:
    cipSecPhase2GWProtocolUseFails.setUnits("Failures")
if mibBuilder.loadTexts:
    cipSecPhase2GWProtocolUseFails.setDescription("The total number of protocol use failures which occurred during processing of all current and previously active IPsec Phase-2 Tunnels.")
_CipSecPhase2GWNoSaFails_Type = Counter32
_CipSecPhase2GWNoSaFails_Object = MibTableColumn
cipSecPhase2GWNoSaFails = _CipSecPhase2GWNoSaFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 5, 1, 25),
    _CipSecPhase2GWNoSaFails_Type()
)
cipSecPhase2GWNoSaFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecPhase2GWNoSaFails.setStatus("current")
if mibBuilder.loadTexts:
    cipSecPhase2GWNoSaFails.setUnits("Failures")
if mibBuilder.loadTexts:
    cipSecPhase2GWNoSaFails.setDescription("The total number of non-existent Security Association in failures which occurred during processing of all current and previous IPsec Phase-2 Tunnels.")
_CipSecPhase2GWSysCapFails_Type = Counter32
_CipSecPhase2GWSysCapFails_Object = MibTableColumn
cipSecPhase2GWSysCapFails = _CipSecPhase2GWSysCapFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 3, 5, 1, 26),
    _CipSecPhase2GWSysCapFails_Type()
)
cipSecPhase2GWSysCapFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecPhase2GWSysCapFails.setStatus("current")
if mibBuilder.loadTexts:
    cipSecPhase2GWSysCapFails.setUnits("Failures")
if mibBuilder.loadTexts:
    cipSecPhase2GWSysCapFails.setDescription("The total number of system capacity failures which occurred during processing of all current and previously active IPsec Phase-2 Tunnels.")
_CipSecHistory_ObjectIdentity = ObjectIdentity
cipSecHistory = _CipSecHistory_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4)
)
_CipSecHistGlobal_ObjectIdentity = ObjectIdentity
cipSecHistGlobal = _CipSecHistGlobal_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 1)
)
_CipSecHistGlobalCntl_ObjectIdentity = ObjectIdentity
cipSecHistGlobalCntl = _CipSecHistGlobalCntl_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 1, 1)
)


class _CipSecHistTableSize_Type(Integer32):
    """Custom type cipSecHistTableSize based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CipSecHistTableSize_Type.__name__ = "Integer32"
_CipSecHistTableSize_Object = MibScalar
cipSecHistTableSize = _CipSecHistTableSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 1, 1, 1),
    _CipSecHistTableSize_Type()
)
cipSecHistTableSize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cipSecHistTableSize.setStatus("current")
if mibBuilder.loadTexts:
    cipSecHistTableSize.setDescription("The window size of the IPsec Phase-1 and Phase-2 History Tables. The IPsec Phase-1 and Phase-2 History Tables are implemented as a sliding window in which only the last n entries are maintained. This object is used specify the number of entries which will be maintained in the IPsec Phase-1 and Phase-2 History Tables. An implementation may choose suitable minimum and maximum values for this element based on the local policy and available resources. If an SNMP SET request specifies a value outside this window for this element, a BAD VALUE may be returned.")


class _CipSecHistCheckPoint_Type(Integer32):
    """Custom type cipSecHistCheckPoint based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("ready", 1),
          ("checkPoint", 2))
    )


_CipSecHistCheckPoint_Type.__name__ = "Integer32"
_CipSecHistCheckPoint_Object = MibScalar
cipSecHistCheckPoint = _CipSecHistCheckPoint_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 1, 1, 2),
    _CipSecHistCheckPoint_Type()
)
cipSecHistCheckPoint.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cipSecHistCheckPoint.setStatus("current")
if mibBuilder.loadTexts:
    cipSecHistCheckPoint.setDescription("The current state of check point processing. This object will return ready when the agent is ready to create on-demand history entries for active IPsec Tunnels or checkPoint when the agent is currently creating on-demand history entries for active IPsec Tunnels. By setting this value to checkPoint, the agent will create: a) an entry in the IPsec Phase-1 Tunnel History for each active IPsec Phase-1 Tunnel and b) an entry in the IPsec Phase-2 Tunnel History Table and an entry in the IPsec Phase-2 Tunnel EndPoint History Table for each active IPsec Phase-2 Tunnel.")
_CipSecHistPhaseOne_ObjectIdentity = ObjectIdentity
cipSecHistPhaseOne = _CipSecHistPhaseOne_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 2)
)
_CikeTunnelHistTable_Object = MibTable
cikeTunnelHistTable = _CikeTunnelHistTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 2, 1)
)
if mibBuilder.loadTexts:
    cikeTunnelHistTable.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunnelHistTable.setDescription("The IPsec Phase-1 Internet Key Exchange Tunnel History Table. This table is implemented as a sliding window in which only the last n entries are maintained. The maximum number of entries is specified by the cipSecHistTableSize object.")
_CikeTunnelHistEntry_Object = MibTableRow
cikeTunnelHistEntry = _CikeTunnelHistEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 2, 1, 1)
)
cikeTunnelHistEntry.setIndexNames(
    (0, "CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunHistIndex"),
)
if mibBuilder.loadTexts:
    cikeTunnelHistEntry.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunnelHistEntry.setDescription("Each entry contains the attributes associated with a previously active IPsec Phase-1 IKE Tunnel.")


class _CikeTunHistIndex_Type(Integer32):
    """Custom type cikeTunHistIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CikeTunHistIndex_Type.__name__ = "Integer32"
_CikeTunHistIndex_Object = MibTableColumn
cikeTunHistIndex = _CikeTunHistIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 2, 1, 1, 1),
    _CikeTunHistIndex_Type()
)
cikeTunHistIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cikeTunHistIndex.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunHistIndex.setDescription("The index of the IPsec Phase-1 IKE Tunnel History Table. The value of the index is a number which begins at one and is incremented with each tunnel that ends. The value of this object will wrap at 2,147,483,647.")


class _CikeTunHistTermReason_Type(Integer32):
    """Custom type cikeTunHistTermReason based on Integer32"""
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
        *(("other", 1),
          ("normal", 2),
          ("operRequest", 3),
          ("peerDelRequest", 4),
          ("peerLost", 5),
          ("localFailure", 6),
          ("checkPointReg", 7))
    )


_CikeTunHistTermReason_Type.__name__ = "Integer32"
_CikeTunHistTermReason_Object = MibTableColumn
cikeTunHistTermReason = _CikeTunHistTermReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 2, 1, 1, 2),
    _CikeTunHistTermReason_Type()
)
cikeTunHistTermReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunHistTermReason.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunHistTermReason.setDescription("The reason the IPsec Phase-1 IKE Tunnel was terminated. Possible reasons include: 1 = other 2 = normal termination 3 = operator request 4 = peer delete request was received 5 = contact with peer was lost 6 = local failure occurred. 7 = operator initiated check point request")


class _CikeTunHistActiveIndex_Type(Integer32):
    """Custom type cikeTunHistActiveIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CikeTunHistActiveIndex_Type.__name__ = "Integer32"
_CikeTunHistActiveIndex_Object = MibTableColumn
cikeTunHistActiveIndex = _CikeTunHistActiveIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 2, 1, 1, 3),
    _CikeTunHistActiveIndex_Type()
)
cikeTunHistActiveIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunHistActiveIndex.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunHistActiveIndex.setDescription("The index of the previously active IPsec Phase-1 IKE Tunnel.")
_CikeTunHistPeerLocalType_Type = IkePeerType
_CikeTunHistPeerLocalType_Object = MibTableColumn
cikeTunHistPeerLocalType = _CikeTunHistPeerLocalType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 2, 1, 1, 4),
    _CikeTunHistPeerLocalType_Type()
)
cikeTunHistPeerLocalType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunHistPeerLocalType.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunHistPeerLocalType.setDescription("The type of local peer identity. The local peer may be identified by: 1. an IP address, or 2. a host name.")
_CikeTunHistPeerLocalValue_Type = DisplayString
_CikeTunHistPeerLocalValue_Object = MibTableColumn
cikeTunHistPeerLocalValue = _CikeTunHistPeerLocalValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 2, 1, 1, 5),
    _CikeTunHistPeerLocalValue_Type()
)
cikeTunHistPeerLocalValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunHistPeerLocalValue.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunHistPeerLocalValue.setDescription("The value of the local peer identity. If the local peer type is an IP Address, then this is the IP Address used to identify the local peer. If the local peer type is a host name, then this is the host name used to identify the local peer.")


class _CikeTunHistPeerIntIndex_Type(Integer32):
    """Custom type cikeTunHistPeerIntIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CikeTunHistPeerIntIndex_Type.__name__ = "Integer32"
_CikeTunHistPeerIntIndex_Object = MibTableColumn
cikeTunHistPeerIntIndex = _CikeTunHistPeerIntIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 2, 1, 1, 6),
    _CikeTunHistPeerIntIndex_Type()
)
cikeTunHistPeerIntIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunHistPeerIntIndex.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunHistPeerIntIndex.setDescription("The internal index of the local-remote peer association. This internal index is used to uniquely identify multiple associations between the local and remote peer.")
_CikeTunHistPeerRemoteType_Type = IkePeerType
_CikeTunHistPeerRemoteType_Object = MibTableColumn
cikeTunHistPeerRemoteType = _CikeTunHistPeerRemoteType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 2, 1, 1, 7),
    _CikeTunHistPeerRemoteType_Type()
)
cikeTunHistPeerRemoteType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunHistPeerRemoteType.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunHistPeerRemoteType.setDescription("The type of remote peer identity. The remote peer may be identified by: 1. an IP address, or 2. a host name.")
_CikeTunHistPeerRemoteValue_Type = DisplayString
_CikeTunHistPeerRemoteValue_Object = MibTableColumn
cikeTunHistPeerRemoteValue = _CikeTunHistPeerRemoteValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 2, 1, 1, 8),
    _CikeTunHistPeerRemoteValue_Type()
)
cikeTunHistPeerRemoteValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunHistPeerRemoteValue.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunHistPeerRemoteValue.setDescription("The value of the remote peer identity. If the remote peer type is an IP Address, then this is the IP Address used to identify the remote peer. If the remote peer type is a host name, then this is the host name used to identify the remote peer.")
_CikeTunHistLocalAddr_Type = IPSIpAddress
_CikeTunHistLocalAddr_Object = MibTableColumn
cikeTunHistLocalAddr = _CikeTunHistLocalAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 2, 1, 1, 9),
    _CikeTunHistLocalAddr_Type()
)
cikeTunHistLocalAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunHistLocalAddr.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunHistLocalAddr.setDescription("The IP address of the local endpoint for the IPsec Phase-1 IKE Tunnel.")
_CikeTunHistLocalName_Type = DisplayString
_CikeTunHistLocalName_Object = MibTableColumn
cikeTunHistLocalName = _CikeTunHistLocalName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 2, 1, 1, 10),
    _CikeTunHistLocalName_Type()
)
cikeTunHistLocalName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunHistLocalName.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunHistLocalName.setDescription("The DNS name of the local IP address for the IPsec Phase-1 IKE Tunnel. If the DNS name associated with the local tunnel endpoint is not known, then the value of this object will be a NULL string.")
_CikeTunHistRemoteAddr_Type = IPSIpAddress
_CikeTunHistRemoteAddr_Object = MibTableColumn
cikeTunHistRemoteAddr = _CikeTunHistRemoteAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 2, 1, 1, 11),
    _CikeTunHistRemoteAddr_Type()
)
cikeTunHistRemoteAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunHistRemoteAddr.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunHistRemoteAddr.setDescription("The IP address of the remote endpoint for the IPsec Phase-1 IKE Tunnel.")
_CikeTunHistRemoteName_Type = DisplayString
_CikeTunHistRemoteName_Object = MibTableColumn
cikeTunHistRemoteName = _CikeTunHistRemoteName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 2, 1, 1, 12),
    _CikeTunHistRemoteName_Type()
)
cikeTunHistRemoteName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunHistRemoteName.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunHistRemoteName.setDescription("The DNS name of the remote IP address of IPsec Phase-1 IKE Tunnel. If the DNS name associated with the remote tunnel endpoint is not known, then the value of this object will be a NULL string.")
_CikeTunHistNegoMode_Type = IkeNegoMode
_CikeTunHistNegoMode_Object = MibTableColumn
cikeTunHistNegoMode = _CikeTunHistNegoMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 2, 1, 1, 13),
    _CikeTunHistNegoMode_Type()
)
cikeTunHistNegoMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunHistNegoMode.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunHistNegoMode.setDescription("The negotiation mode of the IPsec Phase-1 IKE Tunnel.")
_CikeTunHistDiffHellmanGrp_Type = DiffHellmanGrp
_CikeTunHistDiffHellmanGrp_Object = MibTableColumn
cikeTunHistDiffHellmanGrp = _CikeTunHistDiffHellmanGrp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 2, 1, 1, 14),
    _CikeTunHistDiffHellmanGrp_Type()
)
cikeTunHistDiffHellmanGrp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunHistDiffHellmanGrp.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunHistDiffHellmanGrp.setDescription("The Diffie Hellman Group used in IPsec Phase-1 IKE negotiations.")
_CikeTunHistEncryptAlgo_Type = EncryptAlgo
_CikeTunHistEncryptAlgo_Object = MibTableColumn
cikeTunHistEncryptAlgo = _CikeTunHistEncryptAlgo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 2, 1, 1, 15),
    _CikeTunHistEncryptAlgo_Type()
)
cikeTunHistEncryptAlgo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunHistEncryptAlgo.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunHistEncryptAlgo.setDescription("The encryption algorithm used in IPsec Phase-1 IKE negotiations.")
_CikeTunHistHashAlgo_Type = IkeHashAlgo
_CikeTunHistHashAlgo_Object = MibTableColumn
cikeTunHistHashAlgo = _CikeTunHistHashAlgo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 2, 1, 1, 16),
    _CikeTunHistHashAlgo_Type()
)
cikeTunHistHashAlgo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunHistHashAlgo.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunHistHashAlgo.setDescription("The hash algorithm used in IPsec Phase-1 IKE negotiations.")
_CikeTunHistAuthMethod_Type = IkeAuthMethod
_CikeTunHistAuthMethod_Object = MibTableColumn
cikeTunHistAuthMethod = _CikeTunHistAuthMethod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 2, 1, 1, 17),
    _CikeTunHistAuthMethod_Type()
)
cikeTunHistAuthMethod.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunHistAuthMethod.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunHistAuthMethod.setDescription("The authentication method used in IPsec Phase-1 IKE negotiations.")


class _CikeTunHistLifeTime_Type(Integer32):
    """Custom type cikeTunHistLifeTime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CikeTunHistLifeTime_Type.__name__ = "Integer32"
_CikeTunHistLifeTime_Object = MibTableColumn
cikeTunHistLifeTime = _CikeTunHistLifeTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 2, 1, 1, 18),
    _CikeTunHistLifeTime_Type()
)
cikeTunHistLifeTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunHistLifeTime.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunHistLifeTime.setDescription("The negotiated LifeTime of the IPsec Phase-1 IKE Tunnel in seconds.")
_CikeTunHistStartTime_Type = TimeStamp
_CikeTunHistStartTime_Object = MibTableColumn
cikeTunHistStartTime = _CikeTunHistStartTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 2, 1, 1, 19),
    _CikeTunHistStartTime_Type()
)
cikeTunHistStartTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunHistStartTime.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunHistStartTime.setDescription("The value of sysUpTime in hundredths of seconds when the IPsec Phase-1 IKE tunnel was started.")
_CikeTunHistActiveTime_Type = TimeInterval
_CikeTunHistActiveTime_Object = MibTableColumn
cikeTunHistActiveTime = _CikeTunHistActiveTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 2, 1, 1, 20),
    _CikeTunHistActiveTime_Type()
)
cikeTunHistActiveTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunHistActiveTime.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunHistActiveTime.setDescription("The length of time the IPsec Phase-1 IKE tunnel was been active in hundredths of seconds.")
_CikeTunHistTotalRefreshes_Type = Counter32
_CikeTunHistTotalRefreshes_Object = MibTableColumn
cikeTunHistTotalRefreshes = _CikeTunHistTotalRefreshes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 2, 1, 1, 21),
    _CikeTunHistTotalRefreshes_Type()
)
cikeTunHistTotalRefreshes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunHistTotalRefreshes.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunHistTotalRefreshes.setUnits("QM Exchanges")
if mibBuilder.loadTexts:
    cikeTunHistTotalRefreshes.setDescription("The total number of security associations refreshes performed.")
_CikeTunHistTotalSas_Type = Counter32
_CikeTunHistTotalSas_Object = MibTableColumn
cikeTunHistTotalSas = _CikeTunHistTotalSas_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 2, 1, 1, 22),
    _CikeTunHistTotalSas_Type()
)
cikeTunHistTotalSas.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunHistTotalSas.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunHistTotalSas.setUnits("SAs")
if mibBuilder.loadTexts:
    cikeTunHistTotalSas.setDescription("The total number of security associations used during the life of the IPsec Phase-1 IKE Tunnel.")
_CikeTunHistInOctets_Type = Counter32
_CikeTunHistInOctets_Object = MibTableColumn
cikeTunHistInOctets = _CikeTunHistInOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 2, 1, 1, 23),
    _CikeTunHistInOctets_Type()
)
cikeTunHistInOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunHistInOctets.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunHistInOctets.setUnits("Octets")
if mibBuilder.loadTexts:
    cikeTunHistInOctets.setDescription("The total number of octets received by this IPsec Phase-1 IKE Tunnel.")
_CikeTunHistInPkts_Type = Counter32
_CikeTunHistInPkts_Object = MibTableColumn
cikeTunHistInPkts = _CikeTunHistInPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 2, 1, 1, 24),
    _CikeTunHistInPkts_Type()
)
cikeTunHistInPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunHistInPkts.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunHistInPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    cikeTunHistInPkts.setDescription("The total number of packets received by this IPsec Phase-1 IKE Tunnel.")
_CikeTunHistInDropPkts_Type = Counter32
_CikeTunHistInDropPkts_Object = MibTableColumn
cikeTunHistInDropPkts = _CikeTunHistInDropPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 2, 1, 1, 25),
    _CikeTunHistInDropPkts_Type()
)
cikeTunHistInDropPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunHistInDropPkts.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunHistInDropPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    cikeTunHistInDropPkts.setDescription("The total number of packets dropped by this IPsec Phase-1 IKE Tunnel during receive processing.")
_CikeTunHistInNotifys_Type = Counter32
_CikeTunHistInNotifys_Object = MibTableColumn
cikeTunHistInNotifys = _CikeTunHistInNotifys_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 2, 1, 1, 26),
    _CikeTunHistInNotifys_Type()
)
cikeTunHistInNotifys.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunHistInNotifys.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunHistInNotifys.setUnits("Notification Payloads")
if mibBuilder.loadTexts:
    cikeTunHistInNotifys.setDescription("The total number of notifys received by this IPsec Phase-1 IKE Tunnel.")
_CikeTunHistInP2Exchgs_Type = Counter32
_CikeTunHistInP2Exchgs_Object = MibTableColumn
cikeTunHistInP2Exchgs = _CikeTunHistInP2Exchgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 2, 1, 1, 27),
    _CikeTunHistInP2Exchgs_Type()
)
cikeTunHistInP2Exchgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunHistInP2Exchgs.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunHistInP2Exchgs.setUnits("SA Payloads")
if mibBuilder.loadTexts:
    cikeTunHistInP2Exchgs.setDescription("The total number of IPsec Phase-2 exchanges received by this IPsec Phase-1 IKE Tunnel.")
_CikeTunHistInP2ExchgInvalids_Type = Counter32
_CikeTunHistInP2ExchgInvalids_Object = MibTableColumn
cikeTunHistInP2ExchgInvalids = _CikeTunHistInP2ExchgInvalids_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 2, 1, 1, 28),
    _CikeTunHistInP2ExchgInvalids_Type()
)
cikeTunHistInP2ExchgInvalids.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunHistInP2ExchgInvalids.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunHistInP2ExchgInvalids.setUnits("SA Payloads")
if mibBuilder.loadTexts:
    cikeTunHistInP2ExchgInvalids.setDescription("The total number of IPsec Phase-2 exchanges received and found to be invalid by this IPsec Phase-1 IKE Tunnel.")
_CikeTunHistInP2ExchgRejects_Type = Counter32
_CikeTunHistInP2ExchgRejects_Object = MibTableColumn
cikeTunHistInP2ExchgRejects = _CikeTunHistInP2ExchgRejects_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 2, 1, 1, 29),
    _CikeTunHistInP2ExchgRejects_Type()
)
cikeTunHistInP2ExchgRejects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunHistInP2ExchgRejects.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunHistInP2ExchgRejects.setUnits("SA Payloads")
if mibBuilder.loadTexts:
    cikeTunHistInP2ExchgRejects.setDescription("The total number of IPsec Phase-2 exchanges received and rejected by this IPsec Phase-1 IKE Tunnel.")
_CikeTunHistInP2SaDelRequests_Type = Counter32
_CikeTunHistInP2SaDelRequests_Object = MibTableColumn
cikeTunHistInP2SaDelRequests = _CikeTunHistInP2SaDelRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 2, 1, 1, 30),
    _CikeTunHistInP2SaDelRequests_Type()
)
cikeTunHistInP2SaDelRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunHistInP2SaDelRequests.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunHistInP2SaDelRequests.setUnits("Notification Payloads")
if mibBuilder.loadTexts:
    cikeTunHistInP2SaDelRequests.setDescription("The total number of IPsec Phase-2 security association delete requests received by this IPsec Phase-1 IKE Tunnel.")
_CikeTunHistOutOctets_Type = Counter32
_CikeTunHistOutOctets_Object = MibTableColumn
cikeTunHistOutOctets = _CikeTunHistOutOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 2, 1, 1, 31),
    _CikeTunHistOutOctets_Type()
)
cikeTunHistOutOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunHistOutOctets.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunHistOutOctets.setUnits("Octets")
if mibBuilder.loadTexts:
    cikeTunHistOutOctets.setDescription("The total number of octets sent by this IPsec Phase-1 IKE Tunnel.")
_CikeTunHistOutPkts_Type = Counter32
_CikeTunHistOutPkts_Object = MibTableColumn
cikeTunHistOutPkts = _CikeTunHistOutPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 2, 1, 1, 32),
    _CikeTunHistOutPkts_Type()
)
cikeTunHistOutPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunHistOutPkts.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunHistOutPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    cikeTunHistOutPkts.setDescription("The total number of packets sent by this IPsec Phase-1 IKE Tunnel.")
_CikeTunHistOutDropPkts_Type = Counter32
_CikeTunHistOutDropPkts_Object = MibTableColumn
cikeTunHistOutDropPkts = _CikeTunHistOutDropPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 2, 1, 1, 33),
    _CikeTunHistOutDropPkts_Type()
)
cikeTunHistOutDropPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunHistOutDropPkts.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunHistOutDropPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    cikeTunHistOutDropPkts.setDescription("The total number of packets dropped by this IPsec Phase-1 IKE Tunnel during send processing.")
_CikeTunHistOutNotifys_Type = Counter32
_CikeTunHistOutNotifys_Object = MibTableColumn
cikeTunHistOutNotifys = _CikeTunHistOutNotifys_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 2, 1, 1, 34),
    _CikeTunHistOutNotifys_Type()
)
cikeTunHistOutNotifys.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunHistOutNotifys.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunHistOutNotifys.setUnits("Notification Payloads")
if mibBuilder.loadTexts:
    cikeTunHistOutNotifys.setDescription("The total number of notifys sent by this IPsec Phase-1 IKE Tunnel.")
_CikeTunHistOutP2Exchgs_Type = Counter32
_CikeTunHistOutP2Exchgs_Object = MibTableColumn
cikeTunHistOutP2Exchgs = _CikeTunHistOutP2Exchgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 2, 1, 1, 35),
    _CikeTunHistOutP2Exchgs_Type()
)
cikeTunHistOutP2Exchgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunHistOutP2Exchgs.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunHistOutP2Exchgs.setUnits("SA Payloads")
if mibBuilder.loadTexts:
    cikeTunHistOutP2Exchgs.setDescription("The total number of IPsec Phase-2 exchanges sent by this IPsec Phase-1 IKE Tunnel.")
_CikeTunHistOutP2ExchgInvalids_Type = Counter32
_CikeTunHistOutP2ExchgInvalids_Object = MibTableColumn
cikeTunHistOutP2ExchgInvalids = _CikeTunHistOutP2ExchgInvalids_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 2, 1, 1, 36),
    _CikeTunHistOutP2ExchgInvalids_Type()
)
cikeTunHistOutP2ExchgInvalids.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunHistOutP2ExchgInvalids.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunHistOutP2ExchgInvalids.setUnits("SA Payloads")
if mibBuilder.loadTexts:
    cikeTunHistOutP2ExchgInvalids.setDescription("The total number of IPsec Phase-2 exchanges sent and found to be invalid by this IPsec Phase-1 IKE Tunnel.")
_CikeTunHistOutP2ExchgRejects_Type = Counter32
_CikeTunHistOutP2ExchgRejects_Object = MibTableColumn
cikeTunHistOutP2ExchgRejects = _CikeTunHistOutP2ExchgRejects_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 2, 1, 1, 37),
    _CikeTunHistOutP2ExchgRejects_Type()
)
cikeTunHistOutP2ExchgRejects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunHistOutP2ExchgRejects.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunHistOutP2ExchgRejects.setUnits("SA Payloads")
if mibBuilder.loadTexts:
    cikeTunHistOutP2ExchgRejects.setDescription("The total number of IPsec Phase-2 exchanges sent and rejected by this IPsec Phase-1 IKE Tunnel.")
_CikeTunHistOutP2SaDelRequests_Type = Counter32
_CikeTunHistOutP2SaDelRequests_Object = MibTableColumn
cikeTunHistOutP2SaDelRequests = _CikeTunHistOutP2SaDelRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 2, 1, 1, 38),
    _CikeTunHistOutP2SaDelRequests_Type()
)
cikeTunHistOutP2SaDelRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeTunHistOutP2SaDelRequests.setStatus("current")
if mibBuilder.loadTexts:
    cikeTunHistOutP2SaDelRequests.setUnits("Notification Payloads")
if mibBuilder.loadTexts:
    cikeTunHistOutP2SaDelRequests.setDescription("The total number of IPsec Phase-2 security association delete requests sent by this IPsec Phase-1 IKE Tunnel.")
_CipSecHistPhaseTwo_ObjectIdentity = ObjectIdentity
cipSecHistPhaseTwo = _CipSecHistPhaseTwo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3)
)
_CipSecTunnelHistTable_Object = MibTable
cipSecTunnelHistTable = _CipSecTunnelHistTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 1)
)
if mibBuilder.loadTexts:
    cipSecTunnelHistTable.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunnelHistTable.setDescription("The IPsec Phase-2 Tunnel History Table. This table is implemented as a sliding window in which only the last n entries are maintained. The maximum number of entries is specified by the cipSecHistTableSize object.")
_CipSecTunnelHistEntry_Object = MibTableRow
cipSecTunnelHistEntry = _CipSecTunnelHistEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 1, 1)
)
cipSecTunnelHistEntry.setIndexNames(
    (0, "CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHistIndex"),
)
if mibBuilder.loadTexts:
    cipSecTunnelHistEntry.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunnelHistEntry.setDescription("Each entry contains the attributes associated with a previously active IPsec Phase-2 Tunnel.")


class _CipSecTunHistIndex_Type(Integer32):
    """Custom type cipSecTunHistIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CipSecTunHistIndex_Type.__name__ = "Integer32"
_CipSecTunHistIndex_Object = MibTableColumn
cipSecTunHistIndex = _CipSecTunHistIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 1, 1, 1),
    _CipSecTunHistIndex_Type()
)
cipSecTunHistIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cipSecTunHistIndex.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHistIndex.setDescription("The index of the IPsec Phase-2 Tunnel History Table. The value of the index is a number which begins at one and is incremented with each tunnel that ends. The value of this object will wrap at 2,147,483,647.")


class _CipSecTunHistTermReason_Type(Integer32):
    """Custom type cipSecTunHistTermReason based on Integer32"""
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
        *(("other", 1),
          ("normal", 2),
          ("operRequest", 3),
          ("peerDelRequest", 4),
          ("peerLost", 5),
          ("seqNumRollOver", 6),
          ("checkPointReq", 7))
    )


_CipSecTunHistTermReason_Type.__name__ = "Integer32"
_CipSecTunHistTermReason_Object = MibTableColumn
cipSecTunHistTermReason = _CipSecTunHistTermReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 1, 1, 2),
    _CipSecTunHistTermReason_Type()
)
cipSecTunHistTermReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHistTermReason.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHistTermReason.setDescription("The reason the IPsec Phase-2 Tunnel was terminated. Possible reasons include: 1 = other 2 = normal termination 3 = operator request 4 = peer delete request was received 5 = contact with peer was lost 6 = local failure occurred 7 = operator initiated check point request")


class _CipSecTunHistActiveIndex_Type(Integer32):
    """Custom type cipSecTunHistActiveIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CipSecTunHistActiveIndex_Type.__name__ = "Integer32"
_CipSecTunHistActiveIndex_Object = MibTableColumn
cipSecTunHistActiveIndex = _CipSecTunHistActiveIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 1, 1, 3),
    _CipSecTunHistActiveIndex_Type()
)
cipSecTunHistActiveIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHistActiveIndex.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHistActiveIndex.setDescription("The index of the previously active IPsec Phase-2 Tunnel.")


class _CipSecTunHistIkeTunnelIndex_Type(Integer32):
    """Custom type cipSecTunHistIkeTunnelIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CipSecTunHistIkeTunnelIndex_Type.__name__ = "Integer32"
_CipSecTunHistIkeTunnelIndex_Object = MibTableColumn
cipSecTunHistIkeTunnelIndex = _CipSecTunHistIkeTunnelIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 1, 1, 4),
    _CipSecTunHistIkeTunnelIndex_Type()
)
cipSecTunHistIkeTunnelIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHistIkeTunnelIndex.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHistIkeTunnelIndex.setDescription("The index of the associated IPsec Phase-1 Tunnel (cikeTunIndex in the cikeTunnelTable).")
_CipSecTunHistLocalAddr_Type = IPSIpAddress
_CipSecTunHistLocalAddr_Object = MibTableColumn
cipSecTunHistLocalAddr = _CipSecTunHistLocalAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 1, 1, 5),
    _CipSecTunHistLocalAddr_Type()
)
cipSecTunHistLocalAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHistLocalAddr.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHistLocalAddr.setDescription("The IP address of the local endpoint for the IPsec Phase-2 Tunnel.")
_CipSecTunHistRemoteAddr_Type = IPSIpAddress
_CipSecTunHistRemoteAddr_Object = MibTableColumn
cipSecTunHistRemoteAddr = _CipSecTunHistRemoteAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 1, 1, 6),
    _CipSecTunHistRemoteAddr_Type()
)
cipSecTunHistRemoteAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHistRemoteAddr.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHistRemoteAddr.setDescription("The IP address of the remote endpoint for the IPsec Phase-2 Tunnel.")
_CipSecTunHistKeyType_Type = KeyType
_CipSecTunHistKeyType_Object = MibTableColumn
cipSecTunHistKeyType = _CipSecTunHistKeyType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 1, 1, 7),
    _CipSecTunHistKeyType_Type()
)
cipSecTunHistKeyType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHistKeyType.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHistKeyType.setDescription("The type of key used by the IPsec Phase-2 Tunnel.")
_CipSecTunHistEncapMode_Type = EncapMode
_CipSecTunHistEncapMode_Object = MibTableColumn
cipSecTunHistEncapMode = _CipSecTunHistEncapMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 1, 1, 8),
    _CipSecTunHistEncapMode_Type()
)
cipSecTunHistEncapMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHistEncapMode.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHistEncapMode.setDescription("The encapsulation mode used by the IPsec Phase-2 Tunnel.")


class _CipSecTunHistLifeSize_Type(Integer32):
    """Custom type cipSecTunHistLifeSize based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CipSecTunHistLifeSize_Type.__name__ = "Integer32"
_CipSecTunHistLifeSize_Object = MibTableColumn
cipSecTunHistLifeSize = _CipSecTunHistLifeSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 1, 1, 9),
    _CipSecTunHistLifeSize_Type()
)
cipSecTunHistLifeSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHistLifeSize.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHistLifeSize.setUnits("KBytes")
if mibBuilder.loadTexts:
    cipSecTunHistLifeSize.setDescription("The negotiated LifeSize of the IPsec Phase-2 Tunnel in kilobytes.")


class _CipSecTunHistLifeTime_Type(Integer32):
    """Custom type cipSecTunHistLifeTime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CipSecTunHistLifeTime_Type.__name__ = "Integer32"
_CipSecTunHistLifeTime_Object = MibTableColumn
cipSecTunHistLifeTime = _CipSecTunHistLifeTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 1, 1, 10),
    _CipSecTunHistLifeTime_Type()
)
cipSecTunHistLifeTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHistLifeTime.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHistLifeTime.setUnits("Seconds")
if mibBuilder.loadTexts:
    cipSecTunHistLifeTime.setDescription("The negotiated LifeTime of the IPsec Phase-2 Tunnel in seconds.")
_CipSecTunHistStartTime_Type = TimeStamp
_CipSecTunHistStartTime_Object = MibTableColumn
cipSecTunHistStartTime = _CipSecTunHistStartTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 1, 1, 11),
    _CipSecTunHistStartTime_Type()
)
cipSecTunHistStartTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHistStartTime.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHistStartTime.setDescription("The value of sysUpTime in hundredths of seconds when the IPsec Phase-2 Tunnel was started.")
_CipSecTunHistActiveTime_Type = TimeInterval
_CipSecTunHistActiveTime_Object = MibTableColumn
cipSecTunHistActiveTime = _CipSecTunHistActiveTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 1, 1, 12),
    _CipSecTunHistActiveTime_Type()
)
cipSecTunHistActiveTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHistActiveTime.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHistActiveTime.setDescription("The length of time the IPsec Phase-2 Tunnel has been active in hundredths of seconds.")
_CipSecTunHistTotalRefreshes_Type = Counter32
_CipSecTunHistTotalRefreshes_Object = MibTableColumn
cipSecTunHistTotalRefreshes = _CipSecTunHistTotalRefreshes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 1, 1, 13),
    _CipSecTunHistTotalRefreshes_Type()
)
cipSecTunHistTotalRefreshes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHistTotalRefreshes.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHistTotalRefreshes.setUnits("QM Exchanges")
if mibBuilder.loadTexts:
    cipSecTunHistTotalRefreshes.setDescription("The total number of security association refreshes performed.")
_CipSecTunHistTotalSas_Type = Counter32
_CipSecTunHistTotalSas_Object = MibTableColumn
cipSecTunHistTotalSas = _CipSecTunHistTotalSas_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 1, 1, 14),
    _CipSecTunHistTotalSas_Type()
)
cipSecTunHistTotalSas.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHistTotalSas.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHistTotalSas.setUnits("SAs")
if mibBuilder.loadTexts:
    cipSecTunHistTotalSas.setDescription("The total number of security associations used during the life of the IPsec Phase-2 Tunnel.")
_CipSecTunHistInSaDiffHellmanGrp_Type = DiffHellmanGrp
_CipSecTunHistInSaDiffHellmanGrp_Object = MibTableColumn
cipSecTunHistInSaDiffHellmanGrp = _CipSecTunHistInSaDiffHellmanGrp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 1, 1, 15),
    _CipSecTunHistInSaDiffHellmanGrp_Type()
)
cipSecTunHistInSaDiffHellmanGrp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHistInSaDiffHellmanGrp.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHistInSaDiffHellmanGrp.setDescription("The Diffie Hellman Group used by the inbound security association of the IPsec Phase-2 Tunnel.")
_CipSecTunHistInSaEncryptAlgo_Type = EncryptAlgo
_CipSecTunHistInSaEncryptAlgo_Object = MibTableColumn
cipSecTunHistInSaEncryptAlgo = _CipSecTunHistInSaEncryptAlgo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 1, 1, 16),
    _CipSecTunHistInSaEncryptAlgo_Type()
)
cipSecTunHistInSaEncryptAlgo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHistInSaEncryptAlgo.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHistInSaEncryptAlgo.setDescription("The encryption algorithm used by the inbound security association of the IPsec Phase-2 Tunnel.")
_CipSecTunHistInSaAhAuthAlgo_Type = AuthAlgo
_CipSecTunHistInSaAhAuthAlgo_Object = MibTableColumn
cipSecTunHistInSaAhAuthAlgo = _CipSecTunHistInSaAhAuthAlgo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 1, 1, 17),
    _CipSecTunHistInSaAhAuthAlgo_Type()
)
cipSecTunHistInSaAhAuthAlgo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHistInSaAhAuthAlgo.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHistInSaAhAuthAlgo.setDescription("The authentication algorithm used by the inbound authentication header (AH) security association of the IPsec Phase-2 Tunnel.")
_CipSecTunHistInSaEspAuthAlgo_Type = AuthAlgo
_CipSecTunHistInSaEspAuthAlgo_Object = MibTableColumn
cipSecTunHistInSaEspAuthAlgo = _CipSecTunHistInSaEspAuthAlgo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 1, 1, 18),
    _CipSecTunHistInSaEspAuthAlgo_Type()
)
cipSecTunHistInSaEspAuthAlgo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHistInSaEspAuthAlgo.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHistInSaEspAuthAlgo.setDescription("The authentication algorithm used by the inbound encapsulation security protocol (ESP) security association of the IPsec Phase-2 Tunnel.")
_CipSecTunHistInSaDecompAlgo_Type = CompAlgo
_CipSecTunHistInSaDecompAlgo_Object = MibTableColumn
cipSecTunHistInSaDecompAlgo = _CipSecTunHistInSaDecompAlgo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 1, 1, 19),
    _CipSecTunHistInSaDecompAlgo_Type()
)
cipSecTunHistInSaDecompAlgo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHistInSaDecompAlgo.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHistInSaDecompAlgo.setDescription("The decompression algorithm used by the inbound security association of the IPsec Phase-2 Tunnel.")
_CipSecTunHistOutSaDiffHellmanGrp_Type = DiffHellmanGrp
_CipSecTunHistOutSaDiffHellmanGrp_Object = MibTableColumn
cipSecTunHistOutSaDiffHellmanGrp = _CipSecTunHistOutSaDiffHellmanGrp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 1, 1, 20),
    _CipSecTunHistOutSaDiffHellmanGrp_Type()
)
cipSecTunHistOutSaDiffHellmanGrp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHistOutSaDiffHellmanGrp.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHistOutSaDiffHellmanGrp.setDescription("The Diffie Hellman Group used by the outbound security association of the IPsec Phase-2 Tunnel.")
_CipSecTunHistOutSaEncryptAlgo_Type = EncryptAlgo
_CipSecTunHistOutSaEncryptAlgo_Object = MibTableColumn
cipSecTunHistOutSaEncryptAlgo = _CipSecTunHistOutSaEncryptAlgo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 1, 1, 21),
    _CipSecTunHistOutSaEncryptAlgo_Type()
)
cipSecTunHistOutSaEncryptAlgo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHistOutSaEncryptAlgo.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHistOutSaEncryptAlgo.setDescription("The encryption algorithm used by the outbound security association of the IPsec Phase-2 Tunnel.")
_CipSecTunHistOutSaAhAuthAlgo_Type = AuthAlgo
_CipSecTunHistOutSaAhAuthAlgo_Object = MibTableColumn
cipSecTunHistOutSaAhAuthAlgo = _CipSecTunHistOutSaAhAuthAlgo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 1, 1, 22),
    _CipSecTunHistOutSaAhAuthAlgo_Type()
)
cipSecTunHistOutSaAhAuthAlgo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHistOutSaAhAuthAlgo.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHistOutSaAhAuthAlgo.setDescription("The authentication algorithm used by the outbound authentication header (AH) security association of the IPsec Phase-2 Tunnel.")
_CipSecTunHistOutSaEspAuthAlgo_Type = AuthAlgo
_CipSecTunHistOutSaEspAuthAlgo_Object = MibTableColumn
cipSecTunHistOutSaEspAuthAlgo = _CipSecTunHistOutSaEspAuthAlgo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 1, 1, 23),
    _CipSecTunHistOutSaEspAuthAlgo_Type()
)
cipSecTunHistOutSaEspAuthAlgo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHistOutSaEspAuthAlgo.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHistOutSaEspAuthAlgo.setDescription("The authentication algorithm used by the inbound encapsulation security protocol (ESP) security association of the IPsec Phase-2 Tunnel.")
_CipSecTunHistOutSaCompAlgo_Type = CompAlgo
_CipSecTunHistOutSaCompAlgo_Object = MibTableColumn
cipSecTunHistOutSaCompAlgo = _CipSecTunHistOutSaCompAlgo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 1, 1, 24),
    _CipSecTunHistOutSaCompAlgo_Type()
)
cipSecTunHistOutSaCompAlgo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHistOutSaCompAlgo.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHistOutSaCompAlgo.setDescription("The compression algorithm used by the inbound security association of the IPsec Phase-2 Tunnel.")
_CipSecTunHistInOctets_Type = Counter32
_CipSecTunHistInOctets_Object = MibTableColumn
cipSecTunHistInOctets = _CipSecTunHistInOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 1, 1, 25),
    _CipSecTunHistInOctets_Type()
)
cipSecTunHistInOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHistInOctets.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHistInOctets.setUnits("Octets")
if mibBuilder.loadTexts:
    cipSecTunHistInOctets.setDescription("The total number of octets received by this IPsec Phase-2 Tunnel. This value is accumulated BEFORE determining whether or not the packet should be decompressed. See also cipSecTunInOctWraps for the number of times this counter has wrapped.")
_CipSecTunHistHcInOctets_Type = Counter64
_CipSecTunHistHcInOctets_Object = MibTableColumn
cipSecTunHistHcInOctets = _CipSecTunHistHcInOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 1, 1, 26),
    _CipSecTunHistHcInOctets_Type()
)
cipSecTunHistHcInOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHistHcInOctets.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHistHcInOctets.setDescription("A high capacity count of the total number of octets received by this IPsec Phase-2 Tunnel. This value is accumulated BEFORE determining whether or not the packet should be decompressed.")
_CipSecTunHistInOctWraps_Type = Counter32
_CipSecTunHistInOctWraps_Object = MibTableColumn
cipSecTunHistInOctWraps = _CipSecTunHistInOctWraps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 1, 1, 27),
    _CipSecTunHistInOctWraps_Type()
)
cipSecTunHistInOctWraps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHistInOctWraps.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHistInOctWraps.setUnits("Integral units")
if mibBuilder.loadTexts:
    cipSecTunHistInOctWraps.setDescription("The number of times the octets received counter (cipSecTunInOctets) has wrapped.")
_CipSecTunHistInDecompOctets_Type = Counter32
_CipSecTunHistInDecompOctets_Object = MibTableColumn
cipSecTunHistInDecompOctets = _CipSecTunHistInDecompOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 1, 1, 28),
    _CipSecTunHistInDecompOctets_Type()
)
cipSecTunHistInDecompOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHistInDecompOctets.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHistInDecompOctets.setUnits("Octets")
if mibBuilder.loadTexts:
    cipSecTunHistInDecompOctets.setDescription("The total number of decompressed octets received by this IPsec Phase-2 Tunnel. This value is accumulated AFTER the packet is decompressed. If compression is not being used, this value will match the value of cipSecTunHistInOctets. See also cipSecTunInDecompOctWraps for the number of times this counter has wrapped.")
_CipSecTunHistHcInDecompOctets_Type = Counter64
_CipSecTunHistHcInDecompOctets_Object = MibTableColumn
cipSecTunHistHcInDecompOctets = _CipSecTunHistHcInDecompOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 1, 1, 29),
    _CipSecTunHistHcInDecompOctets_Type()
)
cipSecTunHistHcInDecompOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHistHcInDecompOctets.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHistHcInDecompOctets.setDescription("A high capacity count of the total number of decompressed octets received by this IPsec Phase-2 Tunnel. This value is accumulated AFTER the packet is decompressed. If compression is not being used, this value will match the value of cipSecTunHistHcInOctets.")
_CipSecTunHistInDecompOctWraps_Type = Counter32
_CipSecTunHistInDecompOctWraps_Object = MibTableColumn
cipSecTunHistInDecompOctWraps = _CipSecTunHistInDecompOctWraps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 1, 1, 30),
    _CipSecTunHistInDecompOctWraps_Type()
)
cipSecTunHistInDecompOctWraps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHistInDecompOctWraps.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHistInDecompOctWraps.setUnits("Integral units")
if mibBuilder.loadTexts:
    cipSecTunHistInDecompOctWraps.setDescription("The number of times the decompressed octets received counter (cipSecTunInDecompOctets) has wrapped.")
_CipSecTunHistInPkts_Type = Counter32
_CipSecTunHistInPkts_Object = MibTableColumn
cipSecTunHistInPkts = _CipSecTunHistInPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 1, 1, 31),
    _CipSecTunHistInPkts_Type()
)
cipSecTunHistInPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHistInPkts.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHistInPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    cipSecTunHistInPkts.setDescription("The total number of packets received by this IPsec Phase-2 Tunnel.")
_CipSecTunHistInDropPkts_Type = Counter32
_CipSecTunHistInDropPkts_Object = MibTableColumn
cipSecTunHistInDropPkts = _CipSecTunHistInDropPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 1, 1, 32),
    _CipSecTunHistInDropPkts_Type()
)
cipSecTunHistInDropPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHistInDropPkts.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHistInDropPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    cipSecTunHistInDropPkts.setDescription("The total number of packets dropped during receive processing by this IPsec Phase-2 Tunnel. This count does NOT include packets dropped due to Anti-Replay processing.")
_CipSecTunHistInReplayDropPkts_Type = Counter32
_CipSecTunHistInReplayDropPkts_Object = MibTableColumn
cipSecTunHistInReplayDropPkts = _CipSecTunHistInReplayDropPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 1, 1, 33),
    _CipSecTunHistInReplayDropPkts_Type()
)
cipSecTunHistInReplayDropPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHistInReplayDropPkts.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHistInReplayDropPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    cipSecTunHistInReplayDropPkts.setDescription("The total number of packets dropped during receive processing due to Anti-Replay processing by this IPsec Phase-2 Tunnel.")
_CipSecTunHistInAuths_Type = Counter32
_CipSecTunHistInAuths_Object = MibTableColumn
cipSecTunHistInAuths = _CipSecTunHistInAuths_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 1, 1, 34),
    _CipSecTunHistInAuths_Type()
)
cipSecTunHistInAuths.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHistInAuths.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHistInAuths.setUnits("Events")
if mibBuilder.loadTexts:
    cipSecTunHistInAuths.setDescription("The total number of inbound authentication's performed by this IPsec Phase-2 Tunnel.")
_CipSecTunHistInAuthFails_Type = Counter32
_CipSecTunHistInAuthFails_Object = MibTableColumn
cipSecTunHistInAuthFails = _CipSecTunHistInAuthFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 1, 1, 35),
    _CipSecTunHistInAuthFails_Type()
)
cipSecTunHistInAuthFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHistInAuthFails.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHistInAuthFails.setUnits("Failures")
if mibBuilder.loadTexts:
    cipSecTunHistInAuthFails.setDescription("The total number of inbound authentication's which ended in failure by this IPsec Phase-2 Tunnel .")
_CipSecTunHistInDecrypts_Type = Counter32
_CipSecTunHistInDecrypts_Object = MibTableColumn
cipSecTunHistInDecrypts = _CipSecTunHistInDecrypts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 1, 1, 36),
    _CipSecTunHistInDecrypts_Type()
)
cipSecTunHistInDecrypts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHistInDecrypts.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHistInDecrypts.setUnits("Packets")
if mibBuilder.loadTexts:
    cipSecTunHistInDecrypts.setDescription("The total number of inbound decryption's performed by this IPsec Phase-2 Tunnel.")
_CipSecTunHistInDecryptFails_Type = Counter32
_CipSecTunHistInDecryptFails_Object = MibTableColumn
cipSecTunHistInDecryptFails = _CipSecTunHistInDecryptFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 1, 1, 37),
    _CipSecTunHistInDecryptFails_Type()
)
cipSecTunHistInDecryptFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHistInDecryptFails.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHistInDecryptFails.setUnits("Failures")
if mibBuilder.loadTexts:
    cipSecTunHistInDecryptFails.setDescription("The total number of inbound decryption's which ended in failure by this IPsec Phase-2 Tunnel.")
_CipSecTunHistOutOctets_Type = Counter32
_CipSecTunHistOutOctets_Object = MibTableColumn
cipSecTunHistOutOctets = _CipSecTunHistOutOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 1, 1, 38),
    _CipSecTunHistOutOctets_Type()
)
cipSecTunHistOutOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHistOutOctets.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHistOutOctets.setUnits("Octets")
if mibBuilder.loadTexts:
    cipSecTunHistOutOctets.setDescription("The total number of octets sent by this IPsec Phase-2 Tunnel. This value is accumulated AFTER determining whether or not the packet should be compressed. See also cipSecTunOutOctWraps for the number of times this counter has wrapped.")
_CipSecTunHistHcOutOctets_Type = Counter64
_CipSecTunHistHcOutOctets_Object = MibTableColumn
cipSecTunHistHcOutOctets = _CipSecTunHistHcOutOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 1, 1, 39),
    _CipSecTunHistHcOutOctets_Type()
)
cipSecTunHistHcOutOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHistHcOutOctets.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHistHcOutOctets.setDescription("A high capacity count of the total number of octets sent by this IPsec Phase-2 Tunnel. This value is accumulated AFTER determining whether or not the packet should be compressed.")
_CipSecTunHistOutOctWraps_Type = Counter32
_CipSecTunHistOutOctWraps_Object = MibTableColumn
cipSecTunHistOutOctWraps = _CipSecTunHistOutOctWraps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 1, 1, 40),
    _CipSecTunHistOutOctWraps_Type()
)
cipSecTunHistOutOctWraps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHistOutOctWraps.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHistOutOctWraps.setUnits("Integral units")
if mibBuilder.loadTexts:
    cipSecTunHistOutOctWraps.setDescription("The number of times the octets sent counter (cipSecTunOutOctets) has wrapped.")
_CipSecTunHistOutUncompOctets_Type = Counter32
_CipSecTunHistOutUncompOctets_Object = MibTableColumn
cipSecTunHistOutUncompOctets = _CipSecTunHistOutUncompOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 1, 1, 41),
    _CipSecTunHistOutUncompOctets_Type()
)
cipSecTunHistOutUncompOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHistOutUncompOctets.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHistOutUncompOctets.setUnits("Octets")
if mibBuilder.loadTexts:
    cipSecTunHistOutUncompOctets.setDescription("The total number of uncompressed octets sent by this IPsec Phase-2 Tunnel. This value is accumulated BEFORE the packet is compressed. If compression is not being used, this value will match the value of cipSecTunHistOutOctets. See also cipSecTunOutDecompOctWraps for the number of times this counter has wrapped.")
_CipSecTunHistHcOutUncompOctets_Type = Counter64
_CipSecTunHistHcOutUncompOctets_Object = MibTableColumn
cipSecTunHistHcOutUncompOctets = _CipSecTunHistHcOutUncompOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 1, 1, 42),
    _CipSecTunHistHcOutUncompOctets_Type()
)
cipSecTunHistHcOutUncompOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHistHcOutUncompOctets.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHistHcOutUncompOctets.setUnits("Octets")
if mibBuilder.loadTexts:
    cipSecTunHistHcOutUncompOctets.setDescription("A high capacity count of the total number of uncompressed octets sent by this IPsec Phase-2 Tunnel. This value is accumulated BEFORE the packet is compressed. If compression is not being used, this value will match the value of cipSecTunHistHcOutOctets.")
_CipSecTunHistOutUncompOctWraps_Type = Counter32
_CipSecTunHistOutUncompOctWraps_Object = MibTableColumn
cipSecTunHistOutUncompOctWraps = _CipSecTunHistOutUncompOctWraps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 1, 1, 43),
    _CipSecTunHistOutUncompOctWraps_Type()
)
cipSecTunHistOutUncompOctWraps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHistOutUncompOctWraps.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHistOutUncompOctWraps.setUnits("Integral units")
if mibBuilder.loadTexts:
    cipSecTunHistOutUncompOctWraps.setDescription("The number of times the uncompressed octets sent counter (cipSecTunOutUncompOctets) has wrapped.")
_CipSecTunHistOutPkts_Type = Counter32
_CipSecTunHistOutPkts_Object = MibTableColumn
cipSecTunHistOutPkts = _CipSecTunHistOutPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 1, 1, 44),
    _CipSecTunHistOutPkts_Type()
)
cipSecTunHistOutPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHistOutPkts.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHistOutPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    cipSecTunHistOutPkts.setDescription("The total number of packets sent by this IPsec Phase-2 Tunnel.")
_CipSecTunHistOutDropPkts_Type = Counter32
_CipSecTunHistOutDropPkts_Object = MibTableColumn
cipSecTunHistOutDropPkts = _CipSecTunHistOutDropPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 1, 1, 45),
    _CipSecTunHistOutDropPkts_Type()
)
cipSecTunHistOutDropPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHistOutDropPkts.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHistOutDropPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    cipSecTunHistOutDropPkts.setDescription("The total number of packets dropped during send processing by this IPsec Phase-2 Tunnel.")
_CipSecTunHistOutAuths_Type = Counter32
_CipSecTunHistOutAuths_Object = MibTableColumn
cipSecTunHistOutAuths = _CipSecTunHistOutAuths_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 1, 1, 46),
    _CipSecTunHistOutAuths_Type()
)
cipSecTunHistOutAuths.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHistOutAuths.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHistOutAuths.setUnits("Events")
if mibBuilder.loadTexts:
    cipSecTunHistOutAuths.setDescription("The total number of outbound authentication's performed by this IPsec Phase-2 Tunnel.")
_CipSecTunHistOutAuthFails_Type = Counter32
_CipSecTunHistOutAuthFails_Object = MibTableColumn
cipSecTunHistOutAuthFails = _CipSecTunHistOutAuthFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 1, 1, 47),
    _CipSecTunHistOutAuthFails_Type()
)
cipSecTunHistOutAuthFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHistOutAuthFails.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHistOutAuthFails.setUnits("Failures")
if mibBuilder.loadTexts:
    cipSecTunHistOutAuthFails.setDescription("The total number of outbound authentication's which ended in failure by this IPsec Phase-2 Tunnel.")
_CipSecTunHistOutEncrypts_Type = Counter32
_CipSecTunHistOutEncrypts_Object = MibTableColumn
cipSecTunHistOutEncrypts = _CipSecTunHistOutEncrypts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 1, 1, 48),
    _CipSecTunHistOutEncrypts_Type()
)
cipSecTunHistOutEncrypts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHistOutEncrypts.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHistOutEncrypts.setUnits("Packets")
if mibBuilder.loadTexts:
    cipSecTunHistOutEncrypts.setDescription("The total number of outbound encryption's performed by this IPsec Phase-2 Tunnel.")
_CipSecTunHistOutEncryptFails_Type = Counter32
_CipSecTunHistOutEncryptFails_Object = MibTableColumn
cipSecTunHistOutEncryptFails = _CipSecTunHistOutEncryptFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 1, 1, 49),
    _CipSecTunHistOutEncryptFails_Type()
)
cipSecTunHistOutEncryptFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecTunHistOutEncryptFails.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTunHistOutEncryptFails.setUnits("Failures")
if mibBuilder.loadTexts:
    cipSecTunHistOutEncryptFails.setDescription("The total number of outbound encryption's which ended in failure by this IPsec Phase-2 Tunnel.")
_CipSecEndPtHistTable_Object = MibTable
cipSecEndPtHistTable = _CipSecEndPtHistTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 2)
)
if mibBuilder.loadTexts:
    cipSecEndPtHistTable.setStatus("current")
if mibBuilder.loadTexts:
    cipSecEndPtHistTable.setDescription("The IPsec Phase-2 Tunnel Endpoint History Table. This table is implemented as a sliding window in which only the last n entries are maintained. The maximum number of entries is specified by the cipSecHistTableSize object.")
_CipSecEndPtHistEntry_Object = MibTableRow
cipSecEndPtHistEntry = _CipSecEndPtHistEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 2, 1)
)
cipSecEndPtHistEntry.setIndexNames(
    (0, "CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecEndPtHistIndex"),
)
if mibBuilder.loadTexts:
    cipSecEndPtHistEntry.setStatus("current")
if mibBuilder.loadTexts:
    cipSecEndPtHistEntry.setDescription("Each entry contains the attributes associated with a previously active IPsec Phase-2 Tunnel Endpoint.")


class _CipSecEndPtHistIndex_Type(Integer32):
    """Custom type cipSecEndPtHistIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CipSecEndPtHistIndex_Type.__name__ = "Integer32"
_CipSecEndPtHistIndex_Object = MibTableColumn
cipSecEndPtHistIndex = _CipSecEndPtHistIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 2, 1, 1),
    _CipSecEndPtHistIndex_Type()
)
cipSecEndPtHistIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cipSecEndPtHistIndex.setStatus("current")
if mibBuilder.loadTexts:
    cipSecEndPtHistIndex.setDescription("The number of the previously active Endpoint associated with a IPsec Phase-2 Tunnel Table. The value of this index is a number which begins at one and is incremented with each Endpoint associated with an IPsec Phase-2 Tunnel. The value of this object will wrap at 2,147,483,647.")


class _CipSecEndPtHistTunIndex_Type(Integer32):
    """Custom type cipSecEndPtHistTunIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CipSecEndPtHistTunIndex_Type.__name__ = "Integer32"
_CipSecEndPtHistTunIndex_Object = MibTableColumn
cipSecEndPtHistTunIndex = _CipSecEndPtHistTunIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 2, 1, 2),
    _CipSecEndPtHistTunIndex_Type()
)
cipSecEndPtHistTunIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecEndPtHistTunIndex.setStatus("current")
if mibBuilder.loadTexts:
    cipSecEndPtHistTunIndex.setDescription("The index of the previously active IPsec Phase-2 Tunnel Table.")


class _CipSecEndPtHistActiveIndex_Type(Integer32):
    """Custom type cipSecEndPtHistActiveIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CipSecEndPtHistActiveIndex_Type.__name__ = "Integer32"
_CipSecEndPtHistActiveIndex_Object = MibTableColumn
cipSecEndPtHistActiveIndex = _CipSecEndPtHistActiveIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 2, 1, 3),
    _CipSecEndPtHistActiveIndex_Type()
)
cipSecEndPtHistActiveIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecEndPtHistActiveIndex.setStatus("current")
if mibBuilder.loadTexts:
    cipSecEndPtHistActiveIndex.setDescription("The index of the previously active Endpoint.")
_CipSecEndPtHistLocalName_Type = DisplayString
_CipSecEndPtHistLocalName_Object = MibTableColumn
cipSecEndPtHistLocalName = _CipSecEndPtHistLocalName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 2, 1, 4),
    _CipSecEndPtHistLocalName_Type()
)
cipSecEndPtHistLocalName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecEndPtHistLocalName.setStatus("current")
if mibBuilder.loadTexts:
    cipSecEndPtHistLocalName.setDescription("The DNS name of the local Endpoint.")
_CipSecEndPtHistLocalType_Type = EndPtType
_CipSecEndPtHistLocalType_Object = MibTableColumn
cipSecEndPtHistLocalType = _CipSecEndPtHistLocalType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 2, 1, 5),
    _CipSecEndPtHistLocalType_Type()
)
cipSecEndPtHistLocalType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecEndPtHistLocalType.setStatus("current")
if mibBuilder.loadTexts:
    cipSecEndPtHistLocalType.setDescription("The type of identity for the local Endpoint. Possible values are: 1) a single IP address, or 2) an IP address range, or 3) an IP subnet.")
_CipSecEndPtHistLocalAddr1_Type = IPSIpAddress
_CipSecEndPtHistLocalAddr1_Object = MibTableColumn
cipSecEndPtHistLocalAddr1 = _CipSecEndPtHistLocalAddr1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 2, 1, 6),
    _CipSecEndPtHistLocalAddr1_Type()
)
cipSecEndPtHistLocalAddr1.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecEndPtHistLocalAddr1.setStatus("current")
if mibBuilder.loadTexts:
    cipSecEndPtHistLocalAddr1.setDescription("The local Endpoint's first IP address specification. If the local Endpoint type is single IP address, then this is the value of the IP address. If the local Endpoint type is IP subnet, then this is the value of the subnet. If the local Endpoint type is IP address range, then this is the value of beginning IP address of the range.")
_CipSecEndPtHistLocalAddr2_Type = IPSIpAddress
_CipSecEndPtHistLocalAddr2_Object = MibTableColumn
cipSecEndPtHistLocalAddr2 = _CipSecEndPtHistLocalAddr2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 2, 1, 7),
    _CipSecEndPtHistLocalAddr2_Type()
)
cipSecEndPtHistLocalAddr2.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecEndPtHistLocalAddr2.setStatus("current")
if mibBuilder.loadTexts:
    cipSecEndPtHistLocalAddr2.setDescription("The local Endpoint's second IP address specification. If the local Endpoint type is single IP address, then this is the value of the IP address. If the local Endpoint type is IP subnet, then this is the value of the subnet mask. If the local Endpoint type is IP address range, then this is the value of ending IP address of the range.")


class _CipSecEndPtHistLocalProtocol_Type(Integer32):
    """Custom type cipSecEndPtHistLocalProtocol based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CipSecEndPtHistLocalProtocol_Type.__name__ = "Integer32"
_CipSecEndPtHistLocalProtocol_Object = MibTableColumn
cipSecEndPtHistLocalProtocol = _CipSecEndPtHistLocalProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 2, 1, 8),
    _CipSecEndPtHistLocalProtocol_Type()
)
cipSecEndPtHistLocalProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecEndPtHistLocalProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cipSecEndPtHistLocalProtocol.setDescription("The protocol number of the local Endpoint's traffic.")


class _CipSecEndPtHistLocalPort_Type(Integer32):
    """Custom type cipSecEndPtHistLocalPort based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CipSecEndPtHistLocalPort_Type.__name__ = "Integer32"
_CipSecEndPtHistLocalPort_Object = MibTableColumn
cipSecEndPtHistLocalPort = _CipSecEndPtHistLocalPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 2, 1, 9),
    _CipSecEndPtHistLocalPort_Type()
)
cipSecEndPtHistLocalPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecEndPtHistLocalPort.setStatus("current")
if mibBuilder.loadTexts:
    cipSecEndPtHistLocalPort.setDescription("The port number of the local Endpoint's traffic.")
_CipSecEndPtHistRemoteName_Type = DisplayString
_CipSecEndPtHistRemoteName_Object = MibTableColumn
cipSecEndPtHistRemoteName = _CipSecEndPtHistRemoteName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 2, 1, 10),
    _CipSecEndPtHistRemoteName_Type()
)
cipSecEndPtHistRemoteName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecEndPtHistRemoteName.setStatus("current")
if mibBuilder.loadTexts:
    cipSecEndPtHistRemoteName.setDescription("The DNS name of the remote Endpoint.")
_CipSecEndPtHistRemoteType_Type = EndPtType
_CipSecEndPtHistRemoteType_Object = MibTableColumn
cipSecEndPtHistRemoteType = _CipSecEndPtHistRemoteType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 2, 1, 11),
    _CipSecEndPtHistRemoteType_Type()
)
cipSecEndPtHistRemoteType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecEndPtHistRemoteType.setStatus("current")
if mibBuilder.loadTexts:
    cipSecEndPtHistRemoteType.setDescription("The type of identity for the remote Endpoint. Possible values are: 1) a single IP address, or 2) an IP address range, or 3) an IP subnet.")
_CipSecEndPtHistRemoteAddr1_Type = IPSIpAddress
_CipSecEndPtHistRemoteAddr1_Object = MibTableColumn
cipSecEndPtHistRemoteAddr1 = _CipSecEndPtHistRemoteAddr1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 2, 1, 12),
    _CipSecEndPtHistRemoteAddr1_Type()
)
cipSecEndPtHistRemoteAddr1.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecEndPtHistRemoteAddr1.setStatus("current")
if mibBuilder.loadTexts:
    cipSecEndPtHistRemoteAddr1.setDescription("The remote Endpoint's first IP address specification. If the remote Endpoint type is single IP address, then this is the value of the IP address. If the remote Endpoint type is IP subnet, then this is the value of the subnet. If the remote Endpoint type is IP address range, then this is the value of beginning IP address of the range.")
_CipSecEndPtHistRemoteAddr2_Type = IPSIpAddress
_CipSecEndPtHistRemoteAddr2_Object = MibTableColumn
cipSecEndPtHistRemoteAddr2 = _CipSecEndPtHistRemoteAddr2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 2, 1, 13),
    _CipSecEndPtHistRemoteAddr2_Type()
)
cipSecEndPtHistRemoteAddr2.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecEndPtHistRemoteAddr2.setStatus("current")
if mibBuilder.loadTexts:
    cipSecEndPtHistRemoteAddr2.setDescription("The remote Endpoint's second IP address specification. If the remote Endpoint type is single IP address, then this is the value of the IP address. If the remote Endpoint type is IP subnet, then this is the value of the subnet mask. If the remote Endpoint type is IP address range, then this is the value of ending IP address of the range.")


class _CipSecEndPtHistRemoteProtocol_Type(Integer32):
    """Custom type cipSecEndPtHistRemoteProtocol based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CipSecEndPtHistRemoteProtocol_Type.__name__ = "Integer32"
_CipSecEndPtHistRemoteProtocol_Object = MibTableColumn
cipSecEndPtHistRemoteProtocol = _CipSecEndPtHistRemoteProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 2, 1, 14),
    _CipSecEndPtHistRemoteProtocol_Type()
)
cipSecEndPtHistRemoteProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecEndPtHistRemoteProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cipSecEndPtHistRemoteProtocol.setDescription("The protocol number of the remote Endpoint's traffic.")


class _CipSecEndPtHistRemotePort_Type(Integer32):
    """Custom type cipSecEndPtHistRemotePort based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CipSecEndPtHistRemotePort_Type.__name__ = "Integer32"
_CipSecEndPtHistRemotePort_Object = MibTableColumn
cipSecEndPtHistRemotePort = _CipSecEndPtHistRemotePort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 4, 3, 2, 1, 15),
    _CipSecEndPtHistRemotePort_Type()
)
cipSecEndPtHistRemotePort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecEndPtHistRemotePort.setStatus("current")
if mibBuilder.loadTexts:
    cipSecEndPtHistRemotePort.setDescription("The port number of the remote Endpoint's traffic.")
_CipSecFailures_ObjectIdentity = ObjectIdentity
cipSecFailures = _CipSecFailures_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 5)
)
_CipSecFailGlobal_ObjectIdentity = ObjectIdentity
cipSecFailGlobal = _CipSecFailGlobal_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 5, 1)
)
_CipSecFailGlobalCntl_ObjectIdentity = ObjectIdentity
cipSecFailGlobalCntl = _CipSecFailGlobalCntl_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 5, 1, 1)
)


class _CipSecFailTableSize_Type(Integer32):
    """Custom type cipSecFailTableSize based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CipSecFailTableSize_Type.__name__ = "Integer32"
_CipSecFailTableSize_Object = MibScalar
cipSecFailTableSize = _CipSecFailTableSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 5, 1, 1, 1),
    _CipSecFailTableSize_Type()
)
cipSecFailTableSize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cipSecFailTableSize.setStatus("current")
if mibBuilder.loadTexts:
    cipSecFailTableSize.setDescription("The window size of the IPsec Phase-1 and Phase-2 Failure Tables. The IPsec Phase-1 and Phase-2 Failure Tables are implemented as a sliding window in which only the last n entries are maintained. This object is used specify the number of entries which will be maintained in the IPsec Phase-1 and Phase-2 Failure Tables. An implementation may choose suitable minimum and maximum values for this element based on the local policy and available resources. If an SNMP SET request specifies a value outside this window for this element, a BAD VALUE may be returned.")
_CipSecFailPhaseOne_ObjectIdentity = ObjectIdentity
cipSecFailPhaseOne = _CipSecFailPhaseOne_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 5, 2)
)
_CikeFailTable_Object = MibTable
cikeFailTable = _CikeFailTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 5, 2, 1)
)
if mibBuilder.loadTexts:
    cikeFailTable.setStatus("current")
if mibBuilder.loadTexts:
    cikeFailTable.setDescription("The IPsec Phase-1 Failure Table. This table is implemented as a sliding window in which only the last n entries are maintained. The maximum number of entries is specified by the cipSecFailTableSize object.")
_CikeFailEntry_Object = MibTableRow
cikeFailEntry = _CikeFailEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 5, 2, 1, 1)
)
cikeFailEntry.setIndexNames(
    (0, "CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeFailIndex"),
)
if mibBuilder.loadTexts:
    cikeFailEntry.setStatus("current")
if mibBuilder.loadTexts:
    cikeFailEntry.setDescription("Each entry contains the attributes associated with an IPsec Phase-1 failure.")


class _CikeFailIndex_Type(Integer32):
    """Custom type cikeFailIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CikeFailIndex_Type.__name__ = "Integer32"
_CikeFailIndex_Object = MibTableColumn
cikeFailIndex = _CikeFailIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 5, 2, 1, 1, 1),
    _CikeFailIndex_Type()
)
cikeFailIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cikeFailIndex.setStatus("current")
if mibBuilder.loadTexts:
    cikeFailIndex.setDescription("The IPsec Phase-1 Failure Table index. The value of the index is a number which begins at one and is incremented with each IPsec Phase-1 failure. The value of this object will wrap at 2,147,483,647.")


class _CikeFailReason_Type(Integer32):
    """Custom type cikeFailReason based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10,
              11,
              12,
              13,
              14,
              15,
              16,
              17)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("peerDelRequest", 2),
          ("peerLost", 3),
          ("localFailure", 4),
          ("authFailure", 5),
          ("hashValidation", 6),
          ("encryptFailure", 7),
          ("internalError", 8),
          ("sysCapExceeded", 9),
          ("proposalFailure", 10),
          ("peerCertUnavailable", 11),
          ("peerCertNotValid", 12),
          ("localCertExpired", 13),
          ("crlFailure", 14),
          ("peerEncodingError", 15),
          ("nonExistentSa", 16),
          ("operRequest", 17))
    )


_CikeFailReason_Type.__name__ = "Integer32"
_CikeFailReason_Object = MibTableColumn
cikeFailReason = _CikeFailReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 5, 2, 1, 1, 2),
    _CikeFailReason_Type()
)
cikeFailReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeFailReason.setStatus("current")
if mibBuilder.loadTexts:
    cikeFailReason.setDescription("The reason for the failure. Possible reasons include: 1 = other 2 = peer delete request was received 3 = contact with peer was lost 4 = local failure occurred 5 = authentication failure 6 = hash validation failure 7 = encryption failure 8 = internal error occurred 9 = system capacity failure 10 = proposal failure 11 = peer's certificate is unavailable 12 = peer's certificate was found invalid 13 = local certificate expired 14 = certificate revoke list (crl) failure 15 = peer encoding error 16 = non-existent security association 17 = operator requested termination.")
_CikeFailTime_Type = TimeStamp
_CikeFailTime_Object = MibTableColumn
cikeFailTime = _CikeFailTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 5, 2, 1, 1, 3),
    _CikeFailTime_Type()
)
cikeFailTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeFailTime.setStatus("current")
if mibBuilder.loadTexts:
    cikeFailTime.setDescription("The value of sysUpTime in hundredths of seconds at the time of the failure.")
_CikeFailLocalType_Type = IkePeerType
_CikeFailLocalType_Object = MibTableColumn
cikeFailLocalType = _CikeFailLocalType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 5, 2, 1, 1, 4),
    _CikeFailLocalType_Type()
)
cikeFailLocalType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeFailLocalType.setStatus("current")
if mibBuilder.loadTexts:
    cikeFailLocalType.setDescription("The type of local peer identity. The local peer may be identified by: 1. an IP address, or 2. a host name.")
_CikeFailLocalValue_Type = DisplayString
_CikeFailLocalValue_Object = MibTableColumn
cikeFailLocalValue = _CikeFailLocalValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 5, 2, 1, 1, 5),
    _CikeFailLocalValue_Type()
)
cikeFailLocalValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeFailLocalValue.setStatus("current")
if mibBuilder.loadTexts:
    cikeFailLocalValue.setDescription("The value of the local peer identity. If the local peer type is an IP Address, then this is the IP Address used to identify the local peer. If the local peer type is a host name, then this is the host name used to identify the local peer.")
_CikeFailRemoteType_Type = IkePeerType
_CikeFailRemoteType_Object = MibTableColumn
cikeFailRemoteType = _CikeFailRemoteType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 5, 2, 1, 1, 6),
    _CikeFailRemoteType_Type()
)
cikeFailRemoteType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeFailRemoteType.setStatus("current")
if mibBuilder.loadTexts:
    cikeFailRemoteType.setDescription("The type of remote peer identity. The remote peer may be identified by: 1. an IP address, or 2. a host name.")
_CikeFailRemoteValue_Type = DisplayString
_CikeFailRemoteValue_Object = MibTableColumn
cikeFailRemoteValue = _CikeFailRemoteValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 5, 2, 1, 1, 7),
    _CikeFailRemoteValue_Type()
)
cikeFailRemoteValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeFailRemoteValue.setStatus("current")
if mibBuilder.loadTexts:
    cikeFailRemoteValue.setDescription("The value of the remote peer identity. If the remote peer type is an IP Address, then this is the IP Address used to identify the remote peer. If the remote peer type is a host name, then this is the host name used to identify the remote peer.")
_CikeFailLocalAddr_Type = IPSIpAddress
_CikeFailLocalAddr_Object = MibTableColumn
cikeFailLocalAddr = _CikeFailLocalAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 5, 2, 1, 1, 8),
    _CikeFailLocalAddr_Type()
)
cikeFailLocalAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeFailLocalAddr.setStatus("current")
if mibBuilder.loadTexts:
    cikeFailLocalAddr.setDescription("The IP address of the local peer.")
_CikeFailRemoteAddr_Type = IPSIpAddress
_CikeFailRemoteAddr_Object = MibTableColumn
cikeFailRemoteAddr = _CikeFailRemoteAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 5, 2, 1, 1, 9),
    _CikeFailRemoteAddr_Type()
)
cikeFailRemoteAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cikeFailRemoteAddr.setStatus("current")
if mibBuilder.loadTexts:
    cikeFailRemoteAddr.setDescription("The IP address of the remote peer.")
_CipSecFailPhaseTwo_ObjectIdentity = ObjectIdentity
cipSecFailPhaseTwo = _CipSecFailPhaseTwo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 5, 3)
)
_CipSecFailTable_Object = MibTable
cipSecFailTable = _CipSecFailTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 5, 3, 1)
)
if mibBuilder.loadTexts:
    cipSecFailTable.setStatus("current")
if mibBuilder.loadTexts:
    cipSecFailTable.setDescription("The IPsec Phase-2 Failure Table. This table is implemented as a sliding window in which only the last n entries are maintained. The maximum number of entries is specified by the cipSecFailTableSize object.")
_CipSecFailEntry_Object = MibTableRow
cipSecFailEntry = _CipSecFailEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 5, 3, 1, 1)
)
cipSecFailEntry.setIndexNames(
    (0, "CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecFailIndex"),
)
if mibBuilder.loadTexts:
    cipSecFailEntry.setStatus("current")
if mibBuilder.loadTexts:
    cipSecFailEntry.setDescription("Each entry contains the attributes associated with an IPsec Phase-1 failure.")


class _CipSecFailIndex_Type(Integer32):
    """Custom type cipSecFailIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CipSecFailIndex_Type.__name__ = "Integer32"
_CipSecFailIndex_Object = MibTableColumn
cipSecFailIndex = _CipSecFailIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 5, 3, 1, 1, 1),
    _CipSecFailIndex_Type()
)
cipSecFailIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cipSecFailIndex.setStatus("current")
if mibBuilder.loadTexts:
    cipSecFailIndex.setDescription("The IPsec Phase-2 Failure Table index. The value of the index is a number which begins at one and is incremented with each IPsec Phase-1 failure. The value of this object will wrap at 2,147,483,647.")


class _CipSecFailReason_Type(Integer32):
    """Custom type cipSecFailReason based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10,
              11,
              12,
              13,
              14,
              15,
              16)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("internalError", 2),
          ("peerEncodingError", 3),
          ("proposalFailure", 4),
          ("protocolUseFail", 5),
          ("nonExistentSa", 6),
          ("decryptFailure", 7),
          ("encryptFailure", 8),
          ("inAuthFailure", 9),
          ("outAuthFailure", 10),
          ("compression", 11),
          ("sysCapExceeded", 12),
          ("peerDelRequest", 13),
          ("peerLost", 14),
          ("seqNumRollOver", 15),
          ("operRequest", 16))
    )


_CipSecFailReason_Type.__name__ = "Integer32"
_CipSecFailReason_Object = MibTableColumn
cipSecFailReason = _CipSecFailReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 5, 3, 1, 1, 2),
    _CipSecFailReason_Type()
)
cipSecFailReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecFailReason.setStatus("current")
if mibBuilder.loadTexts:
    cipSecFailReason.setDescription("The reason for the failure. Possible reasons include: 1 = other 2 = internal error occurred 3 = peer encoding error 4 = proposal failure 5 = protocol use failure 6 = non-existent security association 7 = decryption failure 8 = encryption failure 9 = inbound authentication failure 10 = outbound authentication failure 11 = compression failure 12 = system capacity failure 13 = peer delete request was received 14 = contact with peer was lost 15 = sequence number rolled over 16 = operator requested termination.")
_CipSecFailTime_Type = TimeStamp
_CipSecFailTime_Object = MibTableColumn
cipSecFailTime = _CipSecFailTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 5, 3, 1, 1, 3),
    _CipSecFailTime_Type()
)
cipSecFailTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecFailTime.setStatus("current")
if mibBuilder.loadTexts:
    cipSecFailTime.setDescription("The value of sysUpTime in hundredths of seconds at the time of the failure.")


class _CipSecFailTunnelIndex_Type(Integer32):
    """Custom type cipSecFailTunnelIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CipSecFailTunnelIndex_Type.__name__ = "Integer32"
_CipSecFailTunnelIndex_Object = MibTableColumn
cipSecFailTunnelIndex = _CipSecFailTunnelIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 5, 3, 1, 1, 4),
    _CipSecFailTunnelIndex_Type()
)
cipSecFailTunnelIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecFailTunnelIndex.setStatus("current")
if mibBuilder.loadTexts:
    cipSecFailTunnelIndex.setDescription("The Phase-2 Tunnel index (cipSecTunIndex).")


class _CipSecFailSaSpi_Type(Integer32):
    """Custom type cipSecFailSaSpi based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CipSecFailSaSpi_Type.__name__ = "Integer32"
_CipSecFailSaSpi_Object = MibTableColumn
cipSecFailSaSpi = _CipSecFailSaSpi_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 5, 3, 1, 1, 5),
    _CipSecFailSaSpi_Type()
)
cipSecFailSaSpi.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecFailSaSpi.setStatus("current")
if mibBuilder.loadTexts:
    cipSecFailSaSpi.setDescription("The security association SPI value.")
_CipSecFailPktSrcAddr_Type = IPSIpAddress
_CipSecFailPktSrcAddr_Object = MibTableColumn
cipSecFailPktSrcAddr = _CipSecFailPktSrcAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 5, 3, 1, 1, 6),
    _CipSecFailPktSrcAddr_Type()
)
cipSecFailPktSrcAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecFailPktSrcAddr.setStatus("current")
if mibBuilder.loadTexts:
    cipSecFailPktSrcAddr.setDescription("The packet's source IP address.")
_CipSecFailPktDstAddr_Type = IPSIpAddress
_CipSecFailPktDstAddr_Object = MibTableColumn
cipSecFailPktDstAddr = _CipSecFailPktDstAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 5, 3, 1, 1, 7),
    _CipSecFailPktDstAddr_Type()
)
cipSecFailPktDstAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipSecFailPktDstAddr.setStatus("current")
if mibBuilder.loadTexts:
    cipSecFailPktDstAddr.setDescription("The packet's destination IP address.")
_CipSecTrapCntl_ObjectIdentity = ObjectIdentity
cipSecTrapCntl = _CipSecTrapCntl_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 6)
)


class _CipSecTrapCntlIkeTunnelStart_Type(TrapStatus):
    """Custom type cipSecTrapCntlIkeTunnelStart based on TrapStatus"""
    defaultValue = 2


_CipSecTrapCntlIkeTunnelStart_Type.__name__ = "TrapStatus"
_CipSecTrapCntlIkeTunnelStart_Object = MibScalar
cipSecTrapCntlIkeTunnelStart = _CipSecTrapCntlIkeTunnelStart_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 6, 1),
    _CipSecTrapCntlIkeTunnelStart_Type()
)
cipSecTrapCntlIkeTunnelStart.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cipSecTrapCntlIkeTunnelStart.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTrapCntlIkeTunnelStart.setDescription("This object defines the administrative state of sending the IPsec IKE Phase-1 Tunnel Start TRAP")


class _CipSecTrapCntlIkeTunnelStop_Type(TrapStatus):
    """Custom type cipSecTrapCntlIkeTunnelStop based on TrapStatus"""
    defaultValue = 2


_CipSecTrapCntlIkeTunnelStop_Type.__name__ = "TrapStatus"
_CipSecTrapCntlIkeTunnelStop_Object = MibScalar
cipSecTrapCntlIkeTunnelStop = _CipSecTrapCntlIkeTunnelStop_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 6, 2),
    _CipSecTrapCntlIkeTunnelStop_Type()
)
cipSecTrapCntlIkeTunnelStop.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cipSecTrapCntlIkeTunnelStop.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTrapCntlIkeTunnelStop.setDescription("This object defines the administrative state of sending the IPsec IKE Phase-1 Tunnel Stop TRAP")


class _CipSecTrapCntlIkeSysFailure_Type(TrapStatus):
    """Custom type cipSecTrapCntlIkeSysFailure based on TrapStatus"""
    defaultValue = 2


_CipSecTrapCntlIkeSysFailure_Type.__name__ = "TrapStatus"
_CipSecTrapCntlIkeSysFailure_Object = MibScalar
cipSecTrapCntlIkeSysFailure = _CipSecTrapCntlIkeSysFailure_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 6, 3),
    _CipSecTrapCntlIkeSysFailure_Type()
)
cipSecTrapCntlIkeSysFailure.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cipSecTrapCntlIkeSysFailure.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTrapCntlIkeSysFailure.setDescription("This object defines the administrative state of sending the IPsec IKE Phase-1 System Failure TRAP")


class _CipSecTrapCntlIkeCertCrlFailure_Type(TrapStatus):
    """Custom type cipSecTrapCntlIkeCertCrlFailure based on TrapStatus"""
    defaultValue = 2


_CipSecTrapCntlIkeCertCrlFailure_Type.__name__ = "TrapStatus"
_CipSecTrapCntlIkeCertCrlFailure_Object = MibScalar
cipSecTrapCntlIkeCertCrlFailure = _CipSecTrapCntlIkeCertCrlFailure_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 6, 4),
    _CipSecTrapCntlIkeCertCrlFailure_Type()
)
cipSecTrapCntlIkeCertCrlFailure.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cipSecTrapCntlIkeCertCrlFailure.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTrapCntlIkeCertCrlFailure.setDescription("This object defines the administrative state of sending the IPsec IKE Phase-1 Certificate/CRL Failure TRAP")


class _CipSecTrapCntlIkeProtocolFail_Type(TrapStatus):
    """Custom type cipSecTrapCntlIkeProtocolFail based on TrapStatus"""
    defaultValue = 2


_CipSecTrapCntlIkeProtocolFail_Type.__name__ = "TrapStatus"
_CipSecTrapCntlIkeProtocolFail_Object = MibScalar
cipSecTrapCntlIkeProtocolFail = _CipSecTrapCntlIkeProtocolFail_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 6, 5),
    _CipSecTrapCntlIkeProtocolFail_Type()
)
cipSecTrapCntlIkeProtocolFail.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cipSecTrapCntlIkeProtocolFail.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTrapCntlIkeProtocolFail.setDescription("This object defines the administrative state of sending the IPsec IKE Phase-1 Protocol Failure TRAP")


class _CipSecTrapCntlIkeNoSa_Type(TrapStatus):
    """Custom type cipSecTrapCntlIkeNoSa based on TrapStatus"""
    defaultValue = 2


_CipSecTrapCntlIkeNoSa_Type.__name__ = "TrapStatus"
_CipSecTrapCntlIkeNoSa_Object = MibScalar
cipSecTrapCntlIkeNoSa = _CipSecTrapCntlIkeNoSa_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 6, 6),
    _CipSecTrapCntlIkeNoSa_Type()
)
cipSecTrapCntlIkeNoSa.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cipSecTrapCntlIkeNoSa.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTrapCntlIkeNoSa.setDescription("This object defines the administrative state of sending the IPsec IKE Phase-1 No Security Association TRAP")


class _CipSecTrapCntlIpSecTunnelStart_Type(TrapStatus):
    """Custom type cipSecTrapCntlIpSecTunnelStart based on TrapStatus"""
    defaultValue = 2


_CipSecTrapCntlIpSecTunnelStart_Type.__name__ = "TrapStatus"
_CipSecTrapCntlIpSecTunnelStart_Object = MibScalar
cipSecTrapCntlIpSecTunnelStart = _CipSecTrapCntlIpSecTunnelStart_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 6, 7),
    _CipSecTrapCntlIpSecTunnelStart_Type()
)
cipSecTrapCntlIpSecTunnelStart.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cipSecTrapCntlIpSecTunnelStart.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTrapCntlIpSecTunnelStart.setDescription("This object defines the administrative state of sending the IPsec Phase-2 Tunnel Start TRAP")


class _CipSecTrapCntlIpSecTunnelStop_Type(TrapStatus):
    """Custom type cipSecTrapCntlIpSecTunnelStop based on TrapStatus"""
    defaultValue = 2


_CipSecTrapCntlIpSecTunnelStop_Type.__name__ = "TrapStatus"
_CipSecTrapCntlIpSecTunnelStop_Object = MibScalar
cipSecTrapCntlIpSecTunnelStop = _CipSecTrapCntlIpSecTunnelStop_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 6, 8),
    _CipSecTrapCntlIpSecTunnelStop_Type()
)
cipSecTrapCntlIpSecTunnelStop.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cipSecTrapCntlIpSecTunnelStop.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTrapCntlIpSecTunnelStop.setDescription("This object defines the administrative state of sending the IPsec Phase-2 Tunnel Stop TRAP")


class _CipSecTrapCntlIpSecSysFailure_Type(TrapStatus):
    """Custom type cipSecTrapCntlIpSecSysFailure based on TrapStatus"""
    defaultValue = 2


_CipSecTrapCntlIpSecSysFailure_Type.__name__ = "TrapStatus"
_CipSecTrapCntlIpSecSysFailure_Object = MibScalar
cipSecTrapCntlIpSecSysFailure = _CipSecTrapCntlIpSecSysFailure_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 6, 9),
    _CipSecTrapCntlIpSecSysFailure_Type()
)
cipSecTrapCntlIpSecSysFailure.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cipSecTrapCntlIpSecSysFailure.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTrapCntlIpSecSysFailure.setDescription("This object defines the administrative state of sending the IPsec Phase-2 System Failure TRAP")


class _CipSecTrapCntlIpSecSetUpFailure_Type(TrapStatus):
    """Custom type cipSecTrapCntlIpSecSetUpFailure based on TrapStatus"""
    defaultValue = 2


_CipSecTrapCntlIpSecSetUpFailure_Type.__name__ = "TrapStatus"
_CipSecTrapCntlIpSecSetUpFailure_Object = MibScalar
cipSecTrapCntlIpSecSetUpFailure = _CipSecTrapCntlIpSecSetUpFailure_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 6, 10),
    _CipSecTrapCntlIpSecSetUpFailure_Type()
)
cipSecTrapCntlIpSecSetUpFailure.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cipSecTrapCntlIpSecSetUpFailure.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTrapCntlIpSecSetUpFailure.setDescription("This object defines the administrative state of sending the IPsec Phase-2 Set Up Failure TRAP")


class _CipSecTrapCntlIpSecEarlyTunTerm_Type(TrapStatus):
    """Custom type cipSecTrapCntlIpSecEarlyTunTerm based on TrapStatus"""
    defaultValue = 2


_CipSecTrapCntlIpSecEarlyTunTerm_Type.__name__ = "TrapStatus"
_CipSecTrapCntlIpSecEarlyTunTerm_Object = MibScalar
cipSecTrapCntlIpSecEarlyTunTerm = _CipSecTrapCntlIpSecEarlyTunTerm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 6, 11),
    _CipSecTrapCntlIpSecEarlyTunTerm_Type()
)
cipSecTrapCntlIpSecEarlyTunTerm.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cipSecTrapCntlIpSecEarlyTunTerm.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTrapCntlIpSecEarlyTunTerm.setDescription("This object defines the administrative state of sending the IPsec Phase-2 Early Tunnel Termination TRAP")


class _CipSecTrapCntlIpSecProtocolFail_Type(TrapStatus):
    """Custom type cipSecTrapCntlIpSecProtocolFail based on TrapStatus"""
    defaultValue = 2


_CipSecTrapCntlIpSecProtocolFail_Type.__name__ = "TrapStatus"
_CipSecTrapCntlIpSecProtocolFail_Object = MibScalar
cipSecTrapCntlIpSecProtocolFail = _CipSecTrapCntlIpSecProtocolFail_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 6, 12),
    _CipSecTrapCntlIpSecProtocolFail_Type()
)
cipSecTrapCntlIpSecProtocolFail.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cipSecTrapCntlIpSecProtocolFail.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTrapCntlIpSecProtocolFail.setDescription("This object defines the administrative state of sending the IPsec Phase-2 Protocol Failure TRAP")


class _CipSecTrapCntlIpSecNoSa_Type(TrapStatus):
    """Custom type cipSecTrapCntlIpSecNoSa based on TrapStatus"""
    defaultValue = 2


_CipSecTrapCntlIpSecNoSa_Type.__name__ = "TrapStatus"
_CipSecTrapCntlIpSecNoSa_Object = MibScalar
cipSecTrapCntlIpSecNoSa = _CipSecTrapCntlIpSecNoSa_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 1, 6, 13),
    _CipSecTrapCntlIpSecNoSa_Type()
)
cipSecTrapCntlIpSecNoSa.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cipSecTrapCntlIpSecNoSa.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTrapCntlIpSecNoSa.setDescription("This object defines the administrative state of sending the IPsec Phase-2 No Security Association TRAP")
_CipSecMIBNotificationPrefix_ObjectIdentity = ObjectIdentity
cipSecMIBNotificationPrefix = _CipSecMIBNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 2)
)
_CipSecMIBNotifications_ObjectIdentity = ObjectIdentity
cipSecMIBNotifications = _CipSecMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 2, 0)
)
_CipSecMIBConformance_ObjectIdentity = ObjectIdentity
cipSecMIBConformance = _CipSecMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 3)
)
_CipSecMIBGroups_ObjectIdentity = ObjectIdentity
cipSecMIBGroups = _CipSecMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 3, 1)
)
_CipSecMIBCompliances_ObjectIdentity = ObjectIdentity
cipSecMIBCompliances = _CipSecMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 3, 2)
)

# Managed Objects groups

cipSecLevelsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 3, 1, 1)
)
cipSecLevelsGroup.setObjects(
    ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecMibLevel")
)
if mibBuilder.loadTexts:
    cipSecLevelsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cipSecLevelsGroup.setDescription("This group consists of a: 1) IPsec MIB Level")

cipSecPhaseOneGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 3, 1, 2)
)
cipSecPhaseOneGroup.setObjects(
      *(("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeGlobalActiveTunnels"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeGlobalPreviousTunnels"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeGlobalInOctets"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeGlobalInPkts"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeGlobalInDropPkts"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeGlobalInNotifys"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeGlobalInP2Exchgs"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeGlobalInP2ExchgInvalids"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeGlobalInP2ExchgRejects"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeGlobalInP2SaDelRequests"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeGlobalOutOctets"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeGlobalOutPkts"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeGlobalOutDropPkts"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeGlobalOutNotifys"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeGlobalOutP2Exchgs"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeGlobalOutP2ExchgInvalids"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeGlobalOutP2ExchgRejects"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeGlobalOutP2SaDelRequests"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeGlobalInitTunnels"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeGlobalInitTunnelFails"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeGlobalRespTunnelFails"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeGlobalSysCapFails"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeGlobalAuthFails"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeGlobalDecryptFails"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeGlobalHashValidFails"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeGlobalNoSaFails"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePeerLocalAddr"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePeerRemoteAddr"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePeerActiveTime"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePeerActiveTunnelIndex"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunLocalType"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunLocalValue"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunLocalAddr"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunLocalName"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunRemoteType"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunRemoteValue"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunRemoteAddr"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunRemoteName"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunNegoMode"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunDiffHellmanGrp"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunEncryptAlgo"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunHashAlgo"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunAuthMethod"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunLifeTime"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunActiveTime"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunSaRefreshThreshold"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunTotalRefreshes"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunInOctets"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunInPkts"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunInDropPkts"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunInNotifys"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunInP2Exchgs"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunInP2ExchgInvalids"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunInP2ExchgRejects"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunInP2SaDelRequests"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunOutOctets"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunOutPkts"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunOutDropPkts"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunOutNotifys"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunOutP2Exchgs"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunOutP2ExchgInvalids"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunOutP2ExchgRejects"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunOutP2SaDelRequests"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunStatus"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePeerCorrIpSecTunIndex"))
)
if mibBuilder.loadTexts:
    cipSecPhaseOneGroup.setStatus("current")
if mibBuilder.loadTexts:
    cipSecPhaseOneGroup.setDescription("This group consists of: 1) IPsec Phase-1 Global Objects 2) IPsec Phase-1 Peer Table 3) IPsec Phase-1 Tunnel Table 4) IPsec Phase-1 Correlation Table")

cipSecPhaseTwoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 3, 1, 3)
)
cipSecPhaseTwoGroup.setObjects(
      *(("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecGlobalActiveTunnels"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecGlobalPreviousTunnels"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecGlobalInOctets"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecGlobalHcInOctets"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecGlobalInOctWraps"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecGlobalInDecompOctets"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecGlobalHcInDecompOctets"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecGlobalInDecompOctWraps"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecGlobalInPkts"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecGlobalInDrops"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecGlobalInReplayDrops"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecGlobalInAuths"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecGlobalInAuthFails"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecGlobalInDecrypts"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecGlobalInDecryptFails"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecGlobalOutOctets"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecGlobalHcOutOctets"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecGlobalOutOctWraps"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecGlobalOutUncompOctets"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecGlobalHcOutUncompOctets"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecGlobalOutUncompOctWraps"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecGlobalOutPkts"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecGlobalOutDrops"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecGlobalOutAuths"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecGlobalOutAuthFails"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecGlobalOutEncrypts"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecGlobalOutEncryptFails"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecGlobalProtocolUseFails"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecGlobalNoSaFails"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecGlobalSysCapFails"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunIkeTunnelIndex"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunIkeTunnelAlive"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunLocalAddr"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunRemoteAddr"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunKeyType"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunEncapMode"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunLifeSize"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunLifeTime"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunActiveTime"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunSaLifeSizeThreshold"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunSaLifeTimeThreshold"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunTotalRefreshes"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunExpiredSaInstances"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunCurrentSaInstances"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunInSaDiffHellmanGrp"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunInSaEncryptAlgo"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunInSaAhAuthAlgo"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunInSaEspAuthAlgo"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunInSaDecompAlgo"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunOutSaDiffHellmanGrp"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunOutSaEncryptAlgo"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunOutSaAhAuthAlgo"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunOutSaEspAuthAlgo"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunOutSaCompAlgo"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunInOctets"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHcInOctets"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunInOctWraps"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunInDecompOctets"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHcInDecompOctets"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunInDecompOctWraps"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunInPkts"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunInDropPkts"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunInReplayDropPkts"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunInAuths"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunInAuthFails"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunInDecrypts"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunInDecryptFails"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunOutOctets"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHcOutOctets"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunOutOctWraps"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunOutUncompOctets"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHcOutUncompOctets"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunOutUncompOctWraps"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunOutPkts"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunOutDropPkts"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunOutAuths"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunOutAuthFails"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunOutEncrypts"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunOutEncryptFails"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunStatus"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecEndPtLocalName"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecEndPtLocalType"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecEndPtLocalAddr1"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecEndPtLocalAddr2"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecEndPtLocalProtocol"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecEndPtLocalPort"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecEndPtRemoteName"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecEndPtRemoteType"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecEndPtRemoteAddr1"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecEndPtRemoteAddr2"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecEndPtRemoteProtocol"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecEndPtRemotePort"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecSpiDirection"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecSpiValue"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecSpiProtocol"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecSpiStatus"))
)
if mibBuilder.loadTexts:
    cipSecPhaseTwoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cipSecPhaseTwoGroup.setDescription("This group consists of: 1) IPsec Phase-2 Global Statistics 2) IPsec Phase-2 Tunnel Table 3) IPsec Phase-2 Endpoint Table 4) IPsec Phase-2 Security Protection Index Table")

cipSecHistoryGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 3, 1, 4)
)
cipSecHistoryGroup.setObjects(
      *(("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecHistTableSize"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecHistCheckPoint"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunHistTermReason"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunHistActiveIndex"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunHistPeerLocalType"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunHistPeerLocalValue"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunHistPeerIntIndex"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunHistPeerRemoteType"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunHistPeerRemoteValue"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunHistLocalAddr"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunHistLocalName"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunHistRemoteAddr"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunHistRemoteName"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunHistNegoMode"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunHistDiffHellmanGrp"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunHistEncryptAlgo"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunHistHashAlgo"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunHistAuthMethod"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunHistLifeTime"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunHistStartTime"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunHistActiveTime"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunHistTotalRefreshes"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunHistTotalSas"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunHistInOctets"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunHistInPkts"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunHistInDropPkts"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunHistInNotifys"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunHistInP2Exchgs"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunHistInP2ExchgInvalids"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunHistInP2ExchgRejects"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunHistInP2SaDelRequests"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunHistOutOctets"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunHistOutPkts"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunHistOutDropPkts"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunHistOutNotifys"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunHistOutP2Exchgs"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunHistOutP2ExchgInvalids"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunHistOutP2ExchgRejects"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunHistOutP2SaDelRequests"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHistTermReason"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHistActiveIndex"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHistIkeTunnelIndex"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHistLocalAddr"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHistRemoteAddr"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHistKeyType"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHistEncapMode"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHistLifeSize"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHistLifeTime"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHistStartTime"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHistActiveTime"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHistTotalRefreshes"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHistTotalSas"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHistInSaDiffHellmanGrp"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHistInSaEncryptAlgo"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHistInSaAhAuthAlgo"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHistInSaEspAuthAlgo"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHistInSaDecompAlgo"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHistOutSaDiffHellmanGrp"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHistOutSaEncryptAlgo"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHistOutSaAhAuthAlgo"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHistOutSaEspAuthAlgo"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHistOutSaCompAlgo"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHistInOctets"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHistHcInOctets"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHistInOctWraps"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHistInDecompOctets"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHistHcInDecompOctets"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHistInDecompOctWraps"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHistInPkts"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHistInDropPkts"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHistInReplayDropPkts"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHistInAuths"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHistInAuthFails"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHistInDecrypts"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHistInDecryptFails"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHistOutOctets"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHistHcOutOctets"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHistOutOctWraps"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHistOutUncompOctets"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHistHcOutUncompOctets"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHistOutUncompOctWraps"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHistOutPkts"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHistOutDropPkts"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHistOutAuths"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHistOutAuthFails"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHistOutEncrypts"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunHistOutEncryptFails"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecEndPtHistTunIndex"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecEndPtHistActiveIndex"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecEndPtHistLocalName"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecEndPtHistLocalType"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecEndPtHistLocalAddr1"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecEndPtHistLocalAddr2"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecEndPtHistLocalProtocol"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecEndPtHistLocalPort"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecEndPtHistRemoteName"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecEndPtHistRemoteType"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecEndPtHistRemoteAddr1"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecEndPtHistRemoteAddr2"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecEndPtHistRemoteProtocol"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecEndPtHistRemotePort"))
)
if mibBuilder.loadTexts:
    cipSecHistoryGroup.setStatus("current")
if mibBuilder.loadTexts:
    cipSecHistoryGroup.setDescription("This group consists of: 1) IPsec History Global Objects 2) IPsec Phase-1 History Objects 3) IPsec Phase-2 History Objects")

cipSecFailuresGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 3, 1, 5)
)
cipSecFailuresGroup.setObjects(
      *(("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecFailTableSize"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeFailReason"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeFailTime"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeFailLocalType"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeFailLocalValue"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeFailRemoteType"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeFailRemoteValue"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeFailLocalAddr"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeFailRemoteAddr"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecFailReason"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecFailTime"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecFailTunnelIndex"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecFailSaSpi"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecFailPktSrcAddr"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecFailPktDstAddr"))
)
if mibBuilder.loadTexts:
    cipSecFailuresGroup.setStatus("current")
if mibBuilder.loadTexts:
    cipSecFailuresGroup.setDescription("This group consists of: 1) IPsec Failure Global Objects 2) IPsec Phase-1 Tunnel Failure Table 3) IPsec Phase-2 Tunnel Failure Table")

cipSecTrapCntlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 3, 1, 6)
)
cipSecTrapCntlGroup.setObjects(
      *(("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTrapCntlIkeTunnelStart"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTrapCntlIkeTunnelStop"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTrapCntlIkeSysFailure"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTrapCntlIkeCertCrlFailure"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTrapCntlIkeProtocolFail"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTrapCntlIkeNoSa"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTrapCntlIpSecTunnelStart"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTrapCntlIpSecTunnelStop"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTrapCntlIpSecSysFailure"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTrapCntlIpSecSetUpFailure"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTrapCntlIpSecEarlyTunTerm"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTrapCntlIpSecProtocolFail"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTrapCntlIpSecNoSa"))
)
if mibBuilder.loadTexts:
    cipSecTrapCntlGroup.setStatus("current")
if mibBuilder.loadTexts:
    cipSecTrapCntlGroup.setDescription("This group of objects controls the sending of IPsec TRAPs.")

cipSecGWStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 3, 1, 8)
)
cipSecGWStatsGroup.setObjects(
      *(("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePhase1GWActiveTunnels"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePhase1GWPreviousTunnels"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePhase1GWInOctets"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePhase1GWInPkts"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePhase1GWInDropPkts"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePhase1GWInNotifys"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePhase1GWInP2Exchgs"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePhase1GWInP2ExchgInvalids"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePhase1GWInP2ExchgRejects"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePhase1GWInP2SaDelRequests"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePhase1GWOutOctets"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePhase1GWOutPkts"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePhase1GWOutDropPkts"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePhase1GWOutNotifys"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePhase1GWOutP2Exchgs"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePhase1GWOutP2ExchgInvalids"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePhase1GWOutP2ExchgRejects"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePhase1GWOutP2SaDelRequests"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePhase1GWInitTunnels"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePhase1GWInitTunnelFails"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePhase1GWRespTunnelFails"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePhase1GWSysCapFails"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePhase1GWAuthFails"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePhase1GWDecryptFails"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePhase1GWHashValidFails"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePhase1GWNoSaFails"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecPhase2GWActiveTunnels"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecPhase2GWPreviousTunnels"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecPhase2GWInOctets"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecPhase2GWInOctWraps"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecPhase2GWInDecompOctets"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecPhase2GWInDecompOctWraps"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecPhase2GWInPkts"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecPhase2GWInDrops"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecPhase2GWInReplayDrops"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecPhase2GWInAuths"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecPhase2GWInAuthFails"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecPhase2GWInDecrypts"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecPhase2GWInDecryptFails"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecPhase2GWOutOctets"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecPhase2GWOutOctWraps"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecPhase2GWOutUncompOctets"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecPhase2GWOutUncompOctWraps"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecPhase2GWOutPkts"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecPhase2GWOutDrops"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecPhase2GWOutAuths"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecPhase2GWOutAuthFails"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecPhase2GWOutEncrypts"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecPhase2GWOutEncryptFails"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecPhase2GWProtocolUseFails"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecPhase2GWNoSaFails"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecPhase2GWSysCapFails"))
)
if mibBuilder.loadTexts:
    cipSecGWStatsGroup.setStatus("current")


# Notification objects

cikeTunnelStart = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 2, 0, 1)
)
cikeTunnelStart.setObjects(
      *(("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePeerLocalAddr"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePeerRemoteAddr"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunLifeTime"))
)
if mibBuilder.loadTexts:
    cikeTunnelStart.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cikeTunnelStart.setDescription("This notification is generated when an IPsec Phase-1 IKE Tunnel becomes active.")

cikeTunnelStop = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 2, 0, 2)
)
cikeTunnelStop.setObjects(
      *(("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePeerLocalAddr"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePeerRemoteAddr"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunActiveTime"))
)
if mibBuilder.loadTexts:
    cikeTunnelStop.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cikeTunnelStop.setDescription("This notification is generated when an IPsec Phase-1 IKE Tunnel becomes inactive.")

cikeSysFailure = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 2, 0, 3)
)
cikeSysFailure.setObjects(
      *(("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePeerLocalAddr"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePeerRemoteAddr"))
)
if mibBuilder.loadTexts:
    cikeSysFailure.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cikeSysFailure.setDescription("This notification is generated when the processing for an IPsec Phase-1 IKE Tunnel experiences an internal or system capacity error.")

cikeCertCrlFailure = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 2, 0, 4)
)
cikeCertCrlFailure.setObjects(
      *(("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePeerLocalAddr"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePeerRemoteAddr"))
)
if mibBuilder.loadTexts:
    cikeCertCrlFailure.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cikeCertCrlFailure.setDescription("This notification is generated when the processing for an IPsec Phase-1 IKE Tunnel experiences a Certificate or a Certificate Revoke List (CRL) related error.")

cikeProtocolFailure = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 2, 0, 5)
)
cikeProtocolFailure.setObjects(
      *(("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePeerLocalAddr"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePeerRemoteAddr"))
)
if mibBuilder.loadTexts:
    cikeProtocolFailure.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cikeProtocolFailure.setDescription("This notification is generated when the processing for an IPsec Phase-1 IKE Tunnel experiences a protocol related error.")

cikeNoSa = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 2, 0, 6)
)
cikeNoSa.setObjects(
      *(("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePeerLocalAddr"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePeerRemoteAddr"))
)
if mibBuilder.loadTexts:
    cikeNoSa.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cikeNoSa.setDescription("This notification is generated when the processing for an IPsec Phase-1 IKE Tunnel experiences a non-existent security association error.")

cipSecTunnelStart = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 2, 0, 7)
)
cipSecTunnelStart.setObjects(
      *(("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunLifeTime"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunLifeSize"))
)
if mibBuilder.loadTexts:
    cipSecTunnelStart.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cipSecTunnelStart.setDescription("This notification is generated when an IPsec Phase-2 Tunnel becomes active.")

cipSecTunnelStop = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 2, 0, 8)
)
cipSecTunnelStop.setObjects(
    ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunActiveTime")
)
if mibBuilder.loadTexts:
    cipSecTunnelStop.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cipSecTunnelStop.setDescription("This notification is generated when an IPsec Phase-2 Tunnel becomes inactive.")

cipSecSysFailure = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 2, 0, 9)
)
cipSecSysFailure.setObjects(
      *(("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePeerLocalAddr"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePeerRemoteAddr"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunActiveTime"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecSpiProtocol"))
)
if mibBuilder.loadTexts:
    cipSecSysFailure.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cipSecSysFailure.setDescription("This notification is generated when the processing for an IPsec Phase-2 Tunnel experiences an internal or system capacity error.")

cipSecSetUpFailure = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 2, 0, 10)
)
cipSecSetUpFailure.setObjects(
      *(("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePeerLocalAddr"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikePeerRemoteAddr"))
)
if mibBuilder.loadTexts:
    cipSecSetUpFailure.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cipSecSetUpFailure.setDescription("This notification is generated when the setup for an IPsec Phase-2 Tunnel fails.")

cipSecEarlyTunTerm = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 2, 0, 11)
)
cipSecEarlyTunTerm.setObjects(
      *(("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunActiveTime"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecSpiProtocol"))
)
if mibBuilder.loadTexts:
    cipSecEarlyTunTerm.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cipSecEarlyTunTerm.setDescription("This notification is generated when an an IPsec Phase-2 Tunnel is terminated earily or before expected.")

cipSecProtocolFailure = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 2, 0, 12)
)
cipSecProtocolFailure.setObjects(
      *(("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunActiveTime"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecSpiProtocol"))
)
if mibBuilder.loadTexts:
    cipSecProtocolFailure.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cipSecProtocolFailure.setDescription("This notification is generated when the processing for an IPsec Phase-2 Tunnel experiences a protocol related error.")

cipSecNoSa = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 2, 0, 13)
)
if mibBuilder.loadTexts:
    cipSecNoSa.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cipSecNoSa.setDescription("This notification is generated when the processing for an IPsec Phase-2 Tunnel experiences a non-existent security association error.")


# Notifications groups

cipSecNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 3, 1, 7)
)
cipSecNotificationGroup.setObjects(
      *(("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunnelStart"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeTunnelStop"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeSysFailure"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeCertCrlFailure"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeProtocolFailure"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cikeNoSa"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunnelStart"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecTunnelStop"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecSysFailure"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecSetUpFailure"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecEarlyTunTerm"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecProtocolFailure"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecNoSa"))
)
if mibBuilder.loadTexts:
    cipSecNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cipSecNotificationGroup.setDescription("This group contains the notifications for the IPsec MIB.")


# Agent capabilities


# Module compliance

cipSecMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 3, 2, 1)
)
cipSecMIBCompliance.setObjects(
      *(("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecLevelsGroup"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecPhaseOneGroup"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecPhaseTwoGroup"))
)
if mibBuilder.loadTexts:
    cipSecMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cipSecMIBCompliance.setDescription("The compliance statement for SNMP entities the IP Security Protocol. This has been replaced by cipSecMIBComplianceRev1.")

cipSecMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 171, 3, 2, 2)
)
cipSecMIBComplianceRev1.setObjects(
      *(("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecLevelsGroup"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecPhaseOneGroup"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecPhaseTwoGroup"),
        ("CISCO-IPSEC-FLOW-MONITOR-MIB", "cipSecGWStatsGroup"))
)
if mibBuilder.loadTexts:
    cipSecMIBComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cipSecMIBComplianceRev1.setDescription("The compliance statement for SNMP entities the IP Security Protocol.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IPSEC-FLOW-MONITOR-MIB",
    **{"IPSIpAddress": IPSIpAddress,
       "IkePeerType": IkePeerType,
       "IkeNegoMode": IkeNegoMode,
       "IkeHashAlgo": IkeHashAlgo,
       "IkeAuthMethod": IkeAuthMethod,
       "DiffHellmanGrp": DiffHellmanGrp,
       "KeyType": KeyType,
       "EncapMode": EncapMode,
       "EncryptAlgo": EncryptAlgo,
       "AuthAlgo": AuthAlgo,
       "CompAlgo": CompAlgo,
       "EndPtType": EndPtType,
       "TunnelStatus": TunnelStatus,
       "TrapStatus": TrapStatus,
       "ciscoIpSecFlowMonitorMIB": ciscoIpSecFlowMonitorMIB,
       "cipSecMIBObjects": cipSecMIBObjects,
       "cipSecLevels": cipSecLevels,
       "cipSecMibLevel": cipSecMibLevel,
       "cipSecPhaseOne": cipSecPhaseOne,
       "cikeGlobalStats": cikeGlobalStats,
       "cikeGlobalActiveTunnels": cikeGlobalActiveTunnels,
       "cikeGlobalPreviousTunnels": cikeGlobalPreviousTunnels,
       "cikeGlobalInOctets": cikeGlobalInOctets,
       "cikeGlobalInPkts": cikeGlobalInPkts,
       "cikeGlobalInDropPkts": cikeGlobalInDropPkts,
       "cikeGlobalInNotifys": cikeGlobalInNotifys,
       "cikeGlobalInP2Exchgs": cikeGlobalInP2Exchgs,
       "cikeGlobalInP2ExchgInvalids": cikeGlobalInP2ExchgInvalids,
       "cikeGlobalInP2ExchgRejects": cikeGlobalInP2ExchgRejects,
       "cikeGlobalInP2SaDelRequests": cikeGlobalInP2SaDelRequests,
       "cikeGlobalOutOctets": cikeGlobalOutOctets,
       "cikeGlobalOutPkts": cikeGlobalOutPkts,
       "cikeGlobalOutDropPkts": cikeGlobalOutDropPkts,
       "cikeGlobalOutNotifys": cikeGlobalOutNotifys,
       "cikeGlobalOutP2Exchgs": cikeGlobalOutP2Exchgs,
       "cikeGlobalOutP2ExchgInvalids": cikeGlobalOutP2ExchgInvalids,
       "cikeGlobalOutP2ExchgRejects": cikeGlobalOutP2ExchgRejects,
       "cikeGlobalOutP2SaDelRequests": cikeGlobalOutP2SaDelRequests,
       "cikeGlobalInitTunnels": cikeGlobalInitTunnels,
       "cikeGlobalInitTunnelFails": cikeGlobalInitTunnelFails,
       "cikeGlobalRespTunnelFails": cikeGlobalRespTunnelFails,
       "cikeGlobalSysCapFails": cikeGlobalSysCapFails,
       "cikeGlobalAuthFails": cikeGlobalAuthFails,
       "cikeGlobalDecryptFails": cikeGlobalDecryptFails,
       "cikeGlobalHashValidFails": cikeGlobalHashValidFails,
       "cikeGlobalNoSaFails": cikeGlobalNoSaFails,
       "cikePeerTable": cikePeerTable,
       "cikePeerEntry": cikePeerEntry,
       "cikePeerLocalType": cikePeerLocalType,
       "cikePeerLocalValue": cikePeerLocalValue,
       "cikePeerRemoteType": cikePeerRemoteType,
       "cikePeerRemoteValue": cikePeerRemoteValue,
       "cikePeerIntIndex": cikePeerIntIndex,
       "cikePeerLocalAddr": cikePeerLocalAddr,
       "cikePeerRemoteAddr": cikePeerRemoteAddr,
       "cikePeerActiveTime": cikePeerActiveTime,
       "cikePeerActiveTunnelIndex": cikePeerActiveTunnelIndex,
       "cikeTunnelTable": cikeTunnelTable,
       "cikeTunnelEntry": cikeTunnelEntry,
       "cikeTunIndex": cikeTunIndex,
       "cikeTunLocalType": cikeTunLocalType,
       "cikeTunLocalValue": cikeTunLocalValue,
       "cikeTunLocalAddr": cikeTunLocalAddr,
       "cikeTunLocalName": cikeTunLocalName,
       "cikeTunRemoteType": cikeTunRemoteType,
       "cikeTunRemoteValue": cikeTunRemoteValue,
       "cikeTunRemoteAddr": cikeTunRemoteAddr,
       "cikeTunRemoteName": cikeTunRemoteName,
       "cikeTunNegoMode": cikeTunNegoMode,
       "cikeTunDiffHellmanGrp": cikeTunDiffHellmanGrp,
       "cikeTunEncryptAlgo": cikeTunEncryptAlgo,
       "cikeTunHashAlgo": cikeTunHashAlgo,
       "cikeTunAuthMethod": cikeTunAuthMethod,
       "cikeTunLifeTime": cikeTunLifeTime,
       "cikeTunActiveTime": cikeTunActiveTime,
       "cikeTunSaRefreshThreshold": cikeTunSaRefreshThreshold,
       "cikeTunTotalRefreshes": cikeTunTotalRefreshes,
       "cikeTunInOctets": cikeTunInOctets,
       "cikeTunInPkts": cikeTunInPkts,
       "cikeTunInDropPkts": cikeTunInDropPkts,
       "cikeTunInNotifys": cikeTunInNotifys,
       "cikeTunInP2Exchgs": cikeTunInP2Exchgs,
       "cikeTunInP2ExchgInvalids": cikeTunInP2ExchgInvalids,
       "cikeTunInP2ExchgRejects": cikeTunInP2ExchgRejects,
       "cikeTunInP2SaDelRequests": cikeTunInP2SaDelRequests,
       "cikeTunOutOctets": cikeTunOutOctets,
       "cikeTunOutPkts": cikeTunOutPkts,
       "cikeTunOutDropPkts": cikeTunOutDropPkts,
       "cikeTunOutNotifys": cikeTunOutNotifys,
       "cikeTunOutP2Exchgs": cikeTunOutP2Exchgs,
       "cikeTunOutP2ExchgInvalids": cikeTunOutP2ExchgInvalids,
       "cikeTunOutP2ExchgRejects": cikeTunOutP2ExchgRejects,
       "cikeTunOutP2SaDelRequests": cikeTunOutP2SaDelRequests,
       "cikeTunStatus": cikeTunStatus,
       "cikePeerCorrTable": cikePeerCorrTable,
       "cikePeerCorrEntry": cikePeerCorrEntry,
       "cikePeerCorrLocalType": cikePeerCorrLocalType,
       "cikePeerCorrLocalValue": cikePeerCorrLocalValue,
       "cikePeerCorrRemoteType": cikePeerCorrRemoteType,
       "cikePeerCorrRemoteValue": cikePeerCorrRemoteValue,
       "cikePeerCorrIntIndex": cikePeerCorrIntIndex,
       "cikePeerCorrSeqNum": cikePeerCorrSeqNum,
       "cikePeerCorrIpSecTunIndex": cikePeerCorrIpSecTunIndex,
       "cikePhase1GWStatsTable": cikePhase1GWStatsTable,
       "cikePhase1GWStatsEntry": cikePhase1GWStatsEntry,
       "cikePhase1GWActiveTunnels": cikePhase1GWActiveTunnels,
       "cikePhase1GWPreviousTunnels": cikePhase1GWPreviousTunnels,
       "cikePhase1GWInOctets": cikePhase1GWInOctets,
       "cikePhase1GWInPkts": cikePhase1GWInPkts,
       "cikePhase1GWInDropPkts": cikePhase1GWInDropPkts,
       "cikePhase1GWInNotifys": cikePhase1GWInNotifys,
       "cikePhase1GWInP2Exchgs": cikePhase1GWInP2Exchgs,
       "cikePhase1GWInP2ExchgInvalids": cikePhase1GWInP2ExchgInvalids,
       "cikePhase1GWInP2ExchgRejects": cikePhase1GWInP2ExchgRejects,
       "cikePhase1GWInP2SaDelRequests": cikePhase1GWInP2SaDelRequests,
       "cikePhase1GWOutOctets": cikePhase1GWOutOctets,
       "cikePhase1GWOutPkts": cikePhase1GWOutPkts,
       "cikePhase1GWOutDropPkts": cikePhase1GWOutDropPkts,
       "cikePhase1GWOutNotifys": cikePhase1GWOutNotifys,
       "cikePhase1GWOutP2Exchgs": cikePhase1GWOutP2Exchgs,
       "cikePhase1GWOutP2ExchgInvalids": cikePhase1GWOutP2ExchgInvalids,
       "cikePhase1GWOutP2ExchgRejects": cikePhase1GWOutP2ExchgRejects,
       "cikePhase1GWOutP2SaDelRequests": cikePhase1GWOutP2SaDelRequests,
       "cikePhase1GWInitTunnels": cikePhase1GWInitTunnels,
       "cikePhase1GWInitTunnelFails": cikePhase1GWInitTunnelFails,
       "cikePhase1GWRespTunnelFails": cikePhase1GWRespTunnelFails,
       "cikePhase1GWSysCapFails": cikePhase1GWSysCapFails,
       "cikePhase1GWAuthFails": cikePhase1GWAuthFails,
       "cikePhase1GWDecryptFails": cikePhase1GWDecryptFails,
       "cikePhase1GWHashValidFails": cikePhase1GWHashValidFails,
       "cikePhase1GWNoSaFails": cikePhase1GWNoSaFails,
       "cipSecPhaseTwo": cipSecPhaseTwo,
       "cipSecGlobalStats": cipSecGlobalStats,
       "cipSecGlobalActiveTunnels": cipSecGlobalActiveTunnels,
       "cipSecGlobalPreviousTunnels": cipSecGlobalPreviousTunnels,
       "cipSecGlobalInOctets": cipSecGlobalInOctets,
       "cipSecGlobalHcInOctets": cipSecGlobalHcInOctets,
       "cipSecGlobalInOctWraps": cipSecGlobalInOctWraps,
       "cipSecGlobalInDecompOctets": cipSecGlobalInDecompOctets,
       "cipSecGlobalHcInDecompOctets": cipSecGlobalHcInDecompOctets,
       "cipSecGlobalInDecompOctWraps": cipSecGlobalInDecompOctWraps,
       "cipSecGlobalInPkts": cipSecGlobalInPkts,
       "cipSecGlobalInDrops": cipSecGlobalInDrops,
       "cipSecGlobalInReplayDrops": cipSecGlobalInReplayDrops,
       "cipSecGlobalInAuths": cipSecGlobalInAuths,
       "cipSecGlobalInAuthFails": cipSecGlobalInAuthFails,
       "cipSecGlobalInDecrypts": cipSecGlobalInDecrypts,
       "cipSecGlobalInDecryptFails": cipSecGlobalInDecryptFails,
       "cipSecGlobalOutOctets": cipSecGlobalOutOctets,
       "cipSecGlobalHcOutOctets": cipSecGlobalHcOutOctets,
       "cipSecGlobalOutOctWraps": cipSecGlobalOutOctWraps,
       "cipSecGlobalOutUncompOctets": cipSecGlobalOutUncompOctets,
       "cipSecGlobalHcOutUncompOctets": cipSecGlobalHcOutUncompOctets,
       "cipSecGlobalOutUncompOctWraps": cipSecGlobalOutUncompOctWraps,
       "cipSecGlobalOutPkts": cipSecGlobalOutPkts,
       "cipSecGlobalOutDrops": cipSecGlobalOutDrops,
       "cipSecGlobalOutAuths": cipSecGlobalOutAuths,
       "cipSecGlobalOutAuthFails": cipSecGlobalOutAuthFails,
       "cipSecGlobalOutEncrypts": cipSecGlobalOutEncrypts,
       "cipSecGlobalOutEncryptFails": cipSecGlobalOutEncryptFails,
       "cipSecGlobalProtocolUseFails": cipSecGlobalProtocolUseFails,
       "cipSecGlobalNoSaFails": cipSecGlobalNoSaFails,
       "cipSecGlobalSysCapFails": cipSecGlobalSysCapFails,
       "cipSecTunnelTable": cipSecTunnelTable,
       "cipSecTunnelEntry": cipSecTunnelEntry,
       "cipSecTunIndex": cipSecTunIndex,
       "cipSecTunIkeTunnelIndex": cipSecTunIkeTunnelIndex,
       "cipSecTunIkeTunnelAlive": cipSecTunIkeTunnelAlive,
       "cipSecTunLocalAddr": cipSecTunLocalAddr,
       "cipSecTunRemoteAddr": cipSecTunRemoteAddr,
       "cipSecTunKeyType": cipSecTunKeyType,
       "cipSecTunEncapMode": cipSecTunEncapMode,
       "cipSecTunLifeSize": cipSecTunLifeSize,
       "cipSecTunLifeTime": cipSecTunLifeTime,
       "cipSecTunActiveTime": cipSecTunActiveTime,
       "cipSecTunSaLifeSizeThreshold": cipSecTunSaLifeSizeThreshold,
       "cipSecTunSaLifeTimeThreshold": cipSecTunSaLifeTimeThreshold,
       "cipSecTunTotalRefreshes": cipSecTunTotalRefreshes,
       "cipSecTunExpiredSaInstances": cipSecTunExpiredSaInstances,
       "cipSecTunCurrentSaInstances": cipSecTunCurrentSaInstances,
       "cipSecTunInSaDiffHellmanGrp": cipSecTunInSaDiffHellmanGrp,
       "cipSecTunInSaEncryptAlgo": cipSecTunInSaEncryptAlgo,
       "cipSecTunInSaAhAuthAlgo": cipSecTunInSaAhAuthAlgo,
       "cipSecTunInSaEspAuthAlgo": cipSecTunInSaEspAuthAlgo,
       "cipSecTunInSaDecompAlgo": cipSecTunInSaDecompAlgo,
       "cipSecTunOutSaDiffHellmanGrp": cipSecTunOutSaDiffHellmanGrp,
       "cipSecTunOutSaEncryptAlgo": cipSecTunOutSaEncryptAlgo,
       "cipSecTunOutSaAhAuthAlgo": cipSecTunOutSaAhAuthAlgo,
       "cipSecTunOutSaEspAuthAlgo": cipSecTunOutSaEspAuthAlgo,
       "cipSecTunOutSaCompAlgo": cipSecTunOutSaCompAlgo,
       "cipSecTunInOctets": cipSecTunInOctets,
       "cipSecTunHcInOctets": cipSecTunHcInOctets,
       "cipSecTunInOctWraps": cipSecTunInOctWraps,
       "cipSecTunInDecompOctets": cipSecTunInDecompOctets,
       "cipSecTunHcInDecompOctets": cipSecTunHcInDecompOctets,
       "cipSecTunInDecompOctWraps": cipSecTunInDecompOctWraps,
       "cipSecTunInPkts": cipSecTunInPkts,
       "cipSecTunInDropPkts": cipSecTunInDropPkts,
       "cipSecTunInReplayDropPkts": cipSecTunInReplayDropPkts,
       "cipSecTunInAuths": cipSecTunInAuths,
       "cipSecTunInAuthFails": cipSecTunInAuthFails,
       "cipSecTunInDecrypts": cipSecTunInDecrypts,
       "cipSecTunInDecryptFails": cipSecTunInDecryptFails,
       "cipSecTunOutOctets": cipSecTunOutOctets,
       "cipSecTunHcOutOctets": cipSecTunHcOutOctets,
       "cipSecTunOutOctWraps": cipSecTunOutOctWraps,
       "cipSecTunOutUncompOctets": cipSecTunOutUncompOctets,
       "cipSecTunHcOutUncompOctets": cipSecTunHcOutUncompOctets,
       "cipSecTunOutUncompOctWraps": cipSecTunOutUncompOctWraps,
       "cipSecTunOutPkts": cipSecTunOutPkts,
       "cipSecTunOutDropPkts": cipSecTunOutDropPkts,
       "cipSecTunOutAuths": cipSecTunOutAuths,
       "cipSecTunOutAuthFails": cipSecTunOutAuthFails,
       "cipSecTunOutEncrypts": cipSecTunOutEncrypts,
       "cipSecTunOutEncryptFails": cipSecTunOutEncryptFails,
       "cipSecTunStatus": cipSecTunStatus,
       "cipSecEndPtTable": cipSecEndPtTable,
       "cipSecEndPtEntry": cipSecEndPtEntry,
       "cipSecEndPtIndex": cipSecEndPtIndex,
       "cipSecEndPtLocalName": cipSecEndPtLocalName,
       "cipSecEndPtLocalType": cipSecEndPtLocalType,
       "cipSecEndPtLocalAddr1": cipSecEndPtLocalAddr1,
       "cipSecEndPtLocalAddr2": cipSecEndPtLocalAddr2,
       "cipSecEndPtLocalProtocol": cipSecEndPtLocalProtocol,
       "cipSecEndPtLocalPort": cipSecEndPtLocalPort,
       "cipSecEndPtRemoteName": cipSecEndPtRemoteName,
       "cipSecEndPtRemoteType": cipSecEndPtRemoteType,
       "cipSecEndPtRemoteAddr1": cipSecEndPtRemoteAddr1,
       "cipSecEndPtRemoteAddr2": cipSecEndPtRemoteAddr2,
       "cipSecEndPtRemoteProtocol": cipSecEndPtRemoteProtocol,
       "cipSecEndPtRemotePort": cipSecEndPtRemotePort,
       "cipSecSpiTable": cipSecSpiTable,
       "cipSecSpiEntry": cipSecSpiEntry,
       "cipSecSpiIndex": cipSecSpiIndex,
       "cipSecSpiDirection": cipSecSpiDirection,
       "cipSecSpiValue": cipSecSpiValue,
       "cipSecSpiProtocol": cipSecSpiProtocol,
       "cipSecSpiStatus": cipSecSpiStatus,
       "cipSecPhase2GWStatsTable": cipSecPhase2GWStatsTable,
       "cipSecPhase2GWStatsEntry": cipSecPhase2GWStatsEntry,
       "cipSecPhase2GWActiveTunnels": cipSecPhase2GWActiveTunnels,
       "cipSecPhase2GWPreviousTunnels": cipSecPhase2GWPreviousTunnels,
       "cipSecPhase2GWInOctets": cipSecPhase2GWInOctets,
       "cipSecPhase2GWInOctWraps": cipSecPhase2GWInOctWraps,
       "cipSecPhase2GWInDecompOctets": cipSecPhase2GWInDecompOctets,
       "cipSecPhase2GWInDecompOctWraps": cipSecPhase2GWInDecompOctWraps,
       "cipSecPhase2GWInPkts": cipSecPhase2GWInPkts,
       "cipSecPhase2GWInDrops": cipSecPhase2GWInDrops,
       "cipSecPhase2GWInReplayDrops": cipSecPhase2GWInReplayDrops,
       "cipSecPhase2GWInAuths": cipSecPhase2GWInAuths,
       "cipSecPhase2GWInAuthFails": cipSecPhase2GWInAuthFails,
       "cipSecPhase2GWInDecrypts": cipSecPhase2GWInDecrypts,
       "cipSecPhase2GWInDecryptFails": cipSecPhase2GWInDecryptFails,
       "cipSecPhase2GWOutOctets": cipSecPhase2GWOutOctets,
       "cipSecPhase2GWOutOctWraps": cipSecPhase2GWOutOctWraps,
       "cipSecPhase2GWOutUncompOctets": cipSecPhase2GWOutUncompOctets,
       "cipSecPhase2GWOutUncompOctWraps": cipSecPhase2GWOutUncompOctWraps,
       "cipSecPhase2GWOutPkts": cipSecPhase2GWOutPkts,
       "cipSecPhase2GWOutDrops": cipSecPhase2GWOutDrops,
       "cipSecPhase2GWOutAuths": cipSecPhase2GWOutAuths,
       "cipSecPhase2GWOutAuthFails": cipSecPhase2GWOutAuthFails,
       "cipSecPhase2GWOutEncrypts": cipSecPhase2GWOutEncrypts,
       "cipSecPhase2GWOutEncryptFails": cipSecPhase2GWOutEncryptFails,
       "cipSecPhase2GWProtocolUseFails": cipSecPhase2GWProtocolUseFails,
       "cipSecPhase2GWNoSaFails": cipSecPhase2GWNoSaFails,
       "cipSecPhase2GWSysCapFails": cipSecPhase2GWSysCapFails,
       "cipSecHistory": cipSecHistory,
       "cipSecHistGlobal": cipSecHistGlobal,
       "cipSecHistGlobalCntl": cipSecHistGlobalCntl,
       "cipSecHistTableSize": cipSecHistTableSize,
       "cipSecHistCheckPoint": cipSecHistCheckPoint,
       "cipSecHistPhaseOne": cipSecHistPhaseOne,
       "cikeTunnelHistTable": cikeTunnelHistTable,
       "cikeTunnelHistEntry": cikeTunnelHistEntry,
       "cikeTunHistIndex": cikeTunHistIndex,
       "cikeTunHistTermReason": cikeTunHistTermReason,
       "cikeTunHistActiveIndex": cikeTunHistActiveIndex,
       "cikeTunHistPeerLocalType": cikeTunHistPeerLocalType,
       "cikeTunHistPeerLocalValue": cikeTunHistPeerLocalValue,
       "cikeTunHistPeerIntIndex": cikeTunHistPeerIntIndex,
       "cikeTunHistPeerRemoteType": cikeTunHistPeerRemoteType,
       "cikeTunHistPeerRemoteValue": cikeTunHistPeerRemoteValue,
       "cikeTunHistLocalAddr": cikeTunHistLocalAddr,
       "cikeTunHistLocalName": cikeTunHistLocalName,
       "cikeTunHistRemoteAddr": cikeTunHistRemoteAddr,
       "cikeTunHistRemoteName": cikeTunHistRemoteName,
       "cikeTunHistNegoMode": cikeTunHistNegoMode,
       "cikeTunHistDiffHellmanGrp": cikeTunHistDiffHellmanGrp,
       "cikeTunHistEncryptAlgo": cikeTunHistEncryptAlgo,
       "cikeTunHistHashAlgo": cikeTunHistHashAlgo,
       "cikeTunHistAuthMethod": cikeTunHistAuthMethod,
       "cikeTunHistLifeTime": cikeTunHistLifeTime,
       "cikeTunHistStartTime": cikeTunHistStartTime,
       "cikeTunHistActiveTime": cikeTunHistActiveTime,
       "cikeTunHistTotalRefreshes": cikeTunHistTotalRefreshes,
       "cikeTunHistTotalSas": cikeTunHistTotalSas,
       "cikeTunHistInOctets": cikeTunHistInOctets,
       "cikeTunHistInPkts": cikeTunHistInPkts,
       "cikeTunHistInDropPkts": cikeTunHistInDropPkts,
       "cikeTunHistInNotifys": cikeTunHistInNotifys,
       "cikeTunHistInP2Exchgs": cikeTunHistInP2Exchgs,
       "cikeTunHistInP2ExchgInvalids": cikeTunHistInP2ExchgInvalids,
       "cikeTunHistInP2ExchgRejects": cikeTunHistInP2ExchgRejects,
       "cikeTunHistInP2SaDelRequests": cikeTunHistInP2SaDelRequests,
       "cikeTunHistOutOctets": cikeTunHistOutOctets,
       "cikeTunHistOutPkts": cikeTunHistOutPkts,
       "cikeTunHistOutDropPkts": cikeTunHistOutDropPkts,
       "cikeTunHistOutNotifys": cikeTunHistOutNotifys,
       "cikeTunHistOutP2Exchgs": cikeTunHistOutP2Exchgs,
       "cikeTunHistOutP2ExchgInvalids": cikeTunHistOutP2ExchgInvalids,
       "cikeTunHistOutP2ExchgRejects": cikeTunHistOutP2ExchgRejects,
       "cikeTunHistOutP2SaDelRequests": cikeTunHistOutP2SaDelRequests,
       "cipSecHistPhaseTwo": cipSecHistPhaseTwo,
       "cipSecTunnelHistTable": cipSecTunnelHistTable,
       "cipSecTunnelHistEntry": cipSecTunnelHistEntry,
       "cipSecTunHistIndex": cipSecTunHistIndex,
       "cipSecTunHistTermReason": cipSecTunHistTermReason,
       "cipSecTunHistActiveIndex": cipSecTunHistActiveIndex,
       "cipSecTunHistIkeTunnelIndex": cipSecTunHistIkeTunnelIndex,
       "cipSecTunHistLocalAddr": cipSecTunHistLocalAddr,
       "cipSecTunHistRemoteAddr": cipSecTunHistRemoteAddr,
       "cipSecTunHistKeyType": cipSecTunHistKeyType,
       "cipSecTunHistEncapMode": cipSecTunHistEncapMode,
       "cipSecTunHistLifeSize": cipSecTunHistLifeSize,
       "cipSecTunHistLifeTime": cipSecTunHistLifeTime,
       "cipSecTunHistStartTime": cipSecTunHistStartTime,
       "cipSecTunHistActiveTime": cipSecTunHistActiveTime,
       "cipSecTunHistTotalRefreshes": cipSecTunHistTotalRefreshes,
       "cipSecTunHistTotalSas": cipSecTunHistTotalSas,
       "cipSecTunHistInSaDiffHellmanGrp": cipSecTunHistInSaDiffHellmanGrp,
       "cipSecTunHistInSaEncryptAlgo": cipSecTunHistInSaEncryptAlgo,
       "cipSecTunHistInSaAhAuthAlgo": cipSecTunHistInSaAhAuthAlgo,
       "cipSecTunHistInSaEspAuthAlgo": cipSecTunHistInSaEspAuthAlgo,
       "cipSecTunHistInSaDecompAlgo": cipSecTunHistInSaDecompAlgo,
       "cipSecTunHistOutSaDiffHellmanGrp": cipSecTunHistOutSaDiffHellmanGrp,
       "cipSecTunHistOutSaEncryptAlgo": cipSecTunHistOutSaEncryptAlgo,
       "cipSecTunHistOutSaAhAuthAlgo": cipSecTunHistOutSaAhAuthAlgo,
       "cipSecTunHistOutSaEspAuthAlgo": cipSecTunHistOutSaEspAuthAlgo,
       "cipSecTunHistOutSaCompAlgo": cipSecTunHistOutSaCompAlgo,
       "cipSecTunHistInOctets": cipSecTunHistInOctets,
       "cipSecTunHistHcInOctets": cipSecTunHistHcInOctets,
       "cipSecTunHistInOctWraps": cipSecTunHistInOctWraps,
       "cipSecTunHistInDecompOctets": cipSecTunHistInDecompOctets,
       "cipSecTunHistHcInDecompOctets": cipSecTunHistHcInDecompOctets,
       "cipSecTunHistInDecompOctWraps": cipSecTunHistInDecompOctWraps,
       "cipSecTunHistInPkts": cipSecTunHistInPkts,
       "cipSecTunHistInDropPkts": cipSecTunHistInDropPkts,
       "cipSecTunHistInReplayDropPkts": cipSecTunHistInReplayDropPkts,
       "cipSecTunHistInAuths": cipSecTunHistInAuths,
       "cipSecTunHistInAuthFails": cipSecTunHistInAuthFails,
       "cipSecTunHistInDecrypts": cipSecTunHistInDecrypts,
       "cipSecTunHistInDecryptFails": cipSecTunHistInDecryptFails,
       "cipSecTunHistOutOctets": cipSecTunHistOutOctets,
       "cipSecTunHistHcOutOctets": cipSecTunHistHcOutOctets,
       "cipSecTunHistOutOctWraps": cipSecTunHistOutOctWraps,
       "cipSecTunHistOutUncompOctets": cipSecTunHistOutUncompOctets,
       "cipSecTunHistHcOutUncompOctets": cipSecTunHistHcOutUncompOctets,
       "cipSecTunHistOutUncompOctWraps": cipSecTunHistOutUncompOctWraps,
       "cipSecTunHistOutPkts": cipSecTunHistOutPkts,
       "cipSecTunHistOutDropPkts": cipSecTunHistOutDropPkts,
       "cipSecTunHistOutAuths": cipSecTunHistOutAuths,
       "cipSecTunHistOutAuthFails": cipSecTunHistOutAuthFails,
       "cipSecTunHistOutEncrypts": cipSecTunHistOutEncrypts,
       "cipSecTunHistOutEncryptFails": cipSecTunHistOutEncryptFails,
       "cipSecEndPtHistTable": cipSecEndPtHistTable,
       "cipSecEndPtHistEntry": cipSecEndPtHistEntry,
       "cipSecEndPtHistIndex": cipSecEndPtHistIndex,
       "cipSecEndPtHistTunIndex": cipSecEndPtHistTunIndex,
       "cipSecEndPtHistActiveIndex": cipSecEndPtHistActiveIndex,
       "cipSecEndPtHistLocalName": cipSecEndPtHistLocalName,
       "cipSecEndPtHistLocalType": cipSecEndPtHistLocalType,
       "cipSecEndPtHistLocalAddr1": cipSecEndPtHistLocalAddr1,
       "cipSecEndPtHistLocalAddr2": cipSecEndPtHistLocalAddr2,
       "cipSecEndPtHistLocalProtocol": cipSecEndPtHistLocalProtocol,
       "cipSecEndPtHistLocalPort": cipSecEndPtHistLocalPort,
       "cipSecEndPtHistRemoteName": cipSecEndPtHistRemoteName,
       "cipSecEndPtHistRemoteType": cipSecEndPtHistRemoteType,
       "cipSecEndPtHistRemoteAddr1": cipSecEndPtHistRemoteAddr1,
       "cipSecEndPtHistRemoteAddr2": cipSecEndPtHistRemoteAddr2,
       "cipSecEndPtHistRemoteProtocol": cipSecEndPtHistRemoteProtocol,
       "cipSecEndPtHistRemotePort": cipSecEndPtHistRemotePort,
       "cipSecFailures": cipSecFailures,
       "cipSecFailGlobal": cipSecFailGlobal,
       "cipSecFailGlobalCntl": cipSecFailGlobalCntl,
       "cipSecFailTableSize": cipSecFailTableSize,
       "cipSecFailPhaseOne": cipSecFailPhaseOne,
       "cikeFailTable": cikeFailTable,
       "cikeFailEntry": cikeFailEntry,
       "cikeFailIndex": cikeFailIndex,
       "cikeFailReason": cikeFailReason,
       "cikeFailTime": cikeFailTime,
       "cikeFailLocalType": cikeFailLocalType,
       "cikeFailLocalValue": cikeFailLocalValue,
       "cikeFailRemoteType": cikeFailRemoteType,
       "cikeFailRemoteValue": cikeFailRemoteValue,
       "cikeFailLocalAddr": cikeFailLocalAddr,
       "cikeFailRemoteAddr": cikeFailRemoteAddr,
       "cipSecFailPhaseTwo": cipSecFailPhaseTwo,
       "cipSecFailTable": cipSecFailTable,
       "cipSecFailEntry": cipSecFailEntry,
       "cipSecFailIndex": cipSecFailIndex,
       "cipSecFailReason": cipSecFailReason,
       "cipSecFailTime": cipSecFailTime,
       "cipSecFailTunnelIndex": cipSecFailTunnelIndex,
       "cipSecFailSaSpi": cipSecFailSaSpi,
       "cipSecFailPktSrcAddr": cipSecFailPktSrcAddr,
       "cipSecFailPktDstAddr": cipSecFailPktDstAddr,
       "cipSecTrapCntl": cipSecTrapCntl,
       "cipSecTrapCntlIkeTunnelStart": cipSecTrapCntlIkeTunnelStart,
       "cipSecTrapCntlIkeTunnelStop": cipSecTrapCntlIkeTunnelStop,
       "cipSecTrapCntlIkeSysFailure": cipSecTrapCntlIkeSysFailure,
       "cipSecTrapCntlIkeCertCrlFailure": cipSecTrapCntlIkeCertCrlFailure,
       "cipSecTrapCntlIkeProtocolFail": cipSecTrapCntlIkeProtocolFail,
       "cipSecTrapCntlIkeNoSa": cipSecTrapCntlIkeNoSa,
       "cipSecTrapCntlIpSecTunnelStart": cipSecTrapCntlIpSecTunnelStart,
       "cipSecTrapCntlIpSecTunnelStop": cipSecTrapCntlIpSecTunnelStop,
       "cipSecTrapCntlIpSecSysFailure": cipSecTrapCntlIpSecSysFailure,
       "cipSecTrapCntlIpSecSetUpFailure": cipSecTrapCntlIpSecSetUpFailure,
       "cipSecTrapCntlIpSecEarlyTunTerm": cipSecTrapCntlIpSecEarlyTunTerm,
       "cipSecTrapCntlIpSecProtocolFail": cipSecTrapCntlIpSecProtocolFail,
       "cipSecTrapCntlIpSecNoSa": cipSecTrapCntlIpSecNoSa,
       "cipSecMIBNotificationPrefix": cipSecMIBNotificationPrefix,
       "cipSecMIBNotifications": cipSecMIBNotifications,
       "cikeTunnelStart": cikeTunnelStart,
       "cikeTunnelStop": cikeTunnelStop,
       "cikeSysFailure": cikeSysFailure,
       "cikeCertCrlFailure": cikeCertCrlFailure,
       "cikeProtocolFailure": cikeProtocolFailure,
       "cikeNoSa": cikeNoSa,
       "cipSecTunnelStart": cipSecTunnelStart,
       "cipSecTunnelStop": cipSecTunnelStop,
       "cipSecSysFailure": cipSecSysFailure,
       "cipSecSetUpFailure": cipSecSetUpFailure,
       "cipSecEarlyTunTerm": cipSecEarlyTunTerm,
       "cipSecProtocolFailure": cipSecProtocolFailure,
       "cipSecNoSa": cipSecNoSa,
       "cipSecMIBConformance": cipSecMIBConformance,
       "cipSecMIBGroups": cipSecMIBGroups,
       "cipSecLevelsGroup": cipSecLevelsGroup,
       "cipSecPhaseOneGroup": cipSecPhaseOneGroup,
       "cipSecPhaseTwoGroup": cipSecPhaseTwoGroup,
       "cipSecHistoryGroup": cipSecHistoryGroup,
       "cipSecFailuresGroup": cipSecFailuresGroup,
       "cipSecTrapCntlGroup": cipSecTrapCntlGroup,
       "cipSecNotificationGroup": cipSecNotificationGroup,
       "cipSecGWStatsGroup": cipSecGWStatsGroup,
       "cipSecMIBCompliances": cipSecMIBCompliances,
       "cipSecMIBCompliance": cipSecMIBCompliance,
       "cipSecMIBComplianceRev1": cipSecMIBComplianceRev1}
)
