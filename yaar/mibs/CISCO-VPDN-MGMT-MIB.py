# SNMP MIB module (CISCO-VPDN-MGMT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-VPDN-MGMT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:17:06 2026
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

(ciscoExperiment,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoExperiment")

(InterfaceIndexOrZero,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndexOrZero")

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType")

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
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoVpdnMgmtMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 24)
)
if mibBuilder.loadTexts:
    ciscoVpdnMgmtMIB.setRevisions(
        ("2006-01-20 00:00",
         "2004-06-08 00:00",
         "2004-04-02 00:00",
         "2002-07-08 00:00",
         "2002-05-17 00:00",
         "2002-04-02 00:00",
         "2000-01-12 00:00",
         "1999-03-24 00:00",
         "1997-07-15 00:00")
    )
if mibBuilder.loadTexts:
    ciscoVpdnMgmtMIB.setLastUpdated("200906160000Z")
if mibBuilder.loadTexts:
    ciscoVpdnMgmtMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoVpdnMgmtMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-vpdn@cisco.com")
if mibBuilder.loadTexts:
    ciscoVpdnMgmtMIB.setDescription("The MIB module for VPDN. Overview of VPDN MIB MIB description This MIB is to support the Virtual Private Dialup Network (VPDN) feature of Cisco IOS. VPDN handles the forwarding of PPP links from an Internet Provider (ISP) to a Home Gateway. The VPDN MIB provides the operational information on Cisco's VPDN tunnelling implementation. The following entities are managed: 1) Global VPDN information 2) VPDN tunnel information 3) VPDN tunnel's user information 4) Failure history per user The following example configuration shows how the VPDN MIB returns VPDN information, from either CISCO A - Network Access Server (NAS) or CISCO B - Tunnel Server (TS). The User call is projected by either domain name or Dialed Number Identification Service (DNIS). The terms NAS and TS are generic terms refering to the VPDN systems. The following table shows the corresponding technology-specific terms. Network Access Server Tunnel Server ------------------------------ ------------------------- L2F Network Access Server (NAS) Home Gateway (HGW) L2TP L2TP Access Concentrator (LAC) L2TP Network Server (LNS) PPTP PPTP Access Concentrator (PAC) PPTP Network Server (PNS) (NAS) (TS) User ===== Cisco A ===== IP Network ===== Cisco B ===== Server | | +========== VPDN ==========+ 1) The VPDN global entry identifies the system wide VPDN information. 2) The VPDN tunnel table identifies the active VPDN tunnels on Cisco A and Cisco B. The table contains an entry for each active tunnel on the system. 3) The VPDN tunnel user table identifies the active users for each active tunnel on each system and provides relevant information for each user. 4) The VPDN failure history table identifies the last failure recorded per user and provides relevant information. ")


# Types definitions


# TEXTUAL-CONVENTIONS



class TunnelType(TextualConvention, Integer32):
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
        *(("l2f", 1),
          ("l2tp", 2),
          ("pptp", 3))
    )

    if mibBuilder.loadTexts:
        description = "The tunnel type. This is the tunnel protocol of a VPDN tunnel."


class EndpointClass(TextualConvention, Integer32):
    status = "current"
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
        *(("none", 1),
          ("local", 2),
          ("ipV4Address", 3),
          ("macAddress", 4),
          ("magicNumber", 5),
          ("phone", 6))
    )

    if mibBuilder.loadTexts:
        description = "The endpoint discriminator class supplied by the remote peer in a PPP Multilink bundle. RFC 1990 defines the following classes: none: Class 0 - Null Class. No endpoint discriminator is being used. The endpoint discriminator should contain a SnmpAdminString (SIZE (0)) value. local: Class 1 - Locally Assigned Address. This class is defined to permit a local assignment in the case where use of one of the globally unique classes is not possible. The endpoint discriminator should contain a SnmpAdminString (SIZE(1..20)) value. ipV4Address: Class 2 - Internet Protocol (IP) Address. An address in this class contains an IP host address. The endpoint discriminator should contain a InetAddressIPv4 value. macAddress: Class 3 - IEEE 802.1 Globally Assigned MAC Address. An address in this class contains an IEEE 802.1 MAC address in canonical (802.3) format. The endpoint discriminator should contain a MacAddress value. magicNumber: Class 4 - PPP Magic-Number Block. This is not an address but a block of 1 to 5 concatenated 32 bit PPP Magic-Numbers. The endpoint discriminator should contain an OCTET STRING (SIZE (4|8|12|16| 20)) value. phone: Class 5 - Public Switched Network Directory Number. An address in this class contains an octet sequence as defined by I.331 (E.164) representing an international telephone directory number suitable for use to access the endpoint via the public switched telephone network. The endpoint discriminator should contain a SnmpAdminString (SIZE(1..15)) value."
    if mibBuilder.loadTexts:
        reference = "The PPP Multilink Protocol (MP), RFC 1990, Section 5.1.3."


# MIB Managed Objects in the order of their OIDs

_CiscoVpdnMgmtMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoVpdnMgmtMIBNotifs = _CiscoVpdnMgmtMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 0)
)


class _CvpdnNotifSessionID_Type(Integer32):
    """Custom type cvpdnNotifSessionID based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CvpdnNotifSessionID_Type.__name__ = "Integer32"
_CvpdnNotifSessionID_Object = MibScalar
cvpdnNotifSessionID = _CvpdnNotifSessionID_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 0, 1),
    _CvpdnNotifSessionID_Type()
)
cvpdnNotifSessionID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnNotifSessionID.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnNotifSessionID.setDescription("This object contains the local session ID of the L2X session for which this notification has been generated.")


class _CvpdnNotifSessionEvent_Type(Integer32):
    """Custom type cvpdnNotifSessionEvent based on Integer32"""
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
        *(("up", 1),
          ("down", 2),
          ("pwUp", 3),
          ("pwDown", 4))
    )


_CvpdnNotifSessionEvent_Type.__name__ = "Integer32"
_CvpdnNotifSessionEvent_Object = MibScalar
cvpdnNotifSessionEvent = _CvpdnNotifSessionEvent_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 0, 2),
    _CvpdnNotifSessionEvent_Type()
)
cvpdnNotifSessionEvent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnNotifSessionEvent.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnNotifSessionEvent.setDescription("Indicates the event that generated the L2X session notification. The events are represented as follows: up: Session has come up. down: Session has gone down. pwUp: Pseudowire associated with this session has come up. pwDown: Pseudowire associated with this session has gone down. ")
_CiscoVpdnMgmtMIBObjects_ObjectIdentity = ObjectIdentity
ciscoVpdnMgmtMIBObjects = _CiscoVpdnMgmtMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1)
)
_CvpdnSystemInfo_ObjectIdentity = ObjectIdentity
cvpdnSystemInfo = _CvpdnSystemInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 1)
)
_CvpdnTunnelTotal_Type = Gauge32
_CvpdnTunnelTotal_Object = MibScalar
cvpdnTunnelTotal = _CvpdnTunnelTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 1, 1),
    _CvpdnTunnelTotal_Type()
)
cvpdnTunnelTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelTotal.setStatus("obsolete")
if mibBuilder.loadTexts:
    cvpdnTunnelTotal.setUnits("tunnels")
if mibBuilder.loadTexts:
    cvpdnTunnelTotal.setDescription("The total number of VPDN tunnels that are currently active within this system.")
_CvpdnSessionTotal_Type = Gauge32
_CvpdnSessionTotal_Object = MibScalar
cvpdnSessionTotal = _CvpdnSessionTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 1, 2),
    _CvpdnSessionTotal_Type()
)
cvpdnSessionTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSessionTotal.setStatus("obsolete")
if mibBuilder.loadTexts:
    cvpdnSessionTotal.setUnits("users")
if mibBuilder.loadTexts:
    cvpdnSessionTotal.setDescription("The total number of active users in all the active VPDN tunnels within this system.")
_CvpdnDeniedUsersTotal_Type = Counter32
_CvpdnDeniedUsersTotal_Object = MibScalar
cvpdnDeniedUsersTotal = _CvpdnDeniedUsersTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 1, 3),
    _CvpdnDeniedUsersTotal_Type()
)
cvpdnDeniedUsersTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnDeniedUsersTotal.setStatus("obsolete")
if mibBuilder.loadTexts:
    cvpdnDeniedUsersTotal.setUnits("attempts")
if mibBuilder.loadTexts:
    cvpdnDeniedUsersTotal.setDescription("The total number of denied user attempts to all the active VPDN tunnels within this system.")
_CvpdnSystemTable_Object = MibTable
cvpdnSystemTable = _CvpdnSystemTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 1, 4)
)
if mibBuilder.loadTexts:
    cvpdnSystemTable.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSystemTable.setDescription("Table of information about the VPDN system for all tunnel types.")
_CvpdnSystemEntry_Object = MibTableRow
cvpdnSystemEntry = _CvpdnSystemEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 1, 4, 1)
)
cvpdnSystemEntry.setIndexNames(
    (0, "CISCO-VPDN-MGMT-MIB", "cvpdnSystemTunnelType"),
)
if mibBuilder.loadTexts:
    cvpdnSystemEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSystemEntry.setDescription("An entry in the table, containing information about a single type of VPDN tunnel.")
_CvpdnSystemTunnelType_Type = TunnelType
_CvpdnSystemTunnelType_Object = MibTableColumn
cvpdnSystemTunnelType = _CvpdnSystemTunnelType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 1, 4, 1, 1),
    _CvpdnSystemTunnelType_Type()
)
cvpdnSystemTunnelType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cvpdnSystemTunnelType.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSystemTunnelType.setDescription("The tunnel type. This is the tunnel protocol.")
_CvpdnSystemTunnelTotal_Type = Gauge32
_CvpdnSystemTunnelTotal_Object = MibTableColumn
cvpdnSystemTunnelTotal = _CvpdnSystemTunnelTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 1, 4, 1, 2),
    _CvpdnSystemTunnelTotal_Type()
)
cvpdnSystemTunnelTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSystemTunnelTotal.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSystemTunnelTotal.setUnits("tunnels")
if mibBuilder.loadTexts:
    cvpdnSystemTunnelTotal.setDescription("The total number of VPDN tunnels that are currently active of this tunnel type.")
_CvpdnSystemSessionTotal_Type = Gauge32
_CvpdnSystemSessionTotal_Object = MibTableColumn
cvpdnSystemSessionTotal = _CvpdnSystemSessionTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 1, 4, 1, 3),
    _CvpdnSystemSessionTotal_Type()
)
cvpdnSystemSessionTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSystemSessionTotal.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSystemSessionTotal.setUnits("sessions")
if mibBuilder.loadTexts:
    cvpdnSystemSessionTotal.setDescription("The total number of active sessions in all the active VPDN tunnels of this tunnel type.")
_CvpdnSystemDeniedUsersTotal_Type = Counter32
_CvpdnSystemDeniedUsersTotal_Object = MibTableColumn
cvpdnSystemDeniedUsersTotal = _CvpdnSystemDeniedUsersTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 1, 4, 1, 4),
    _CvpdnSystemDeniedUsersTotal_Type()
)
cvpdnSystemDeniedUsersTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSystemDeniedUsersTotal.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSystemDeniedUsersTotal.setUnits("attempts")
if mibBuilder.loadTexts:
    cvpdnSystemDeniedUsersTotal.setDescription("The total number of denied user attempts to all the VPDN tunnels of this tunnel type since last system re-initialization.")
_CvpdnSystemInitialConnReq_Type = Counter32
_CvpdnSystemInitialConnReq_Object = MibTableColumn
cvpdnSystemInitialConnReq = _CvpdnSystemInitialConnReq_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 1, 4, 1, 5),
    _CvpdnSystemInitialConnReq_Type()
)
cvpdnSystemInitialConnReq.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSystemInitialConnReq.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSystemInitialConnReq.setUnits("attempts")
if mibBuilder.loadTexts:
    cvpdnSystemInitialConnReq.setDescription("The total number tunnel connection attempts on all the VPDN tunnels of this tunnel type since last system re-initialization.")
_CvpdnSystemSuccessConnReq_Type = Counter32
_CvpdnSystemSuccessConnReq_Object = MibTableColumn
cvpdnSystemSuccessConnReq = _CvpdnSystemSuccessConnReq_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 1, 4, 1, 6),
    _CvpdnSystemSuccessConnReq_Type()
)
cvpdnSystemSuccessConnReq.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSystemSuccessConnReq.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSystemSuccessConnReq.setUnits("attempts")
if mibBuilder.loadTexts:
    cvpdnSystemSuccessConnReq.setDescription("The total number tunnel Successful connection attempts in VPDN tunnels of this tunnel type since last system re-initialization.")
_CvpdnSystemFailedConnReq_Type = Counter32
_CvpdnSystemFailedConnReq_Object = MibTableColumn
cvpdnSystemFailedConnReq = _CvpdnSystemFailedConnReq_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 1, 4, 1, 7),
    _CvpdnSystemFailedConnReq_Type()
)
cvpdnSystemFailedConnReq.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSystemFailedConnReq.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSystemFailedConnReq.setUnits("attempts")
if mibBuilder.loadTexts:
    cvpdnSystemFailedConnReq.setDescription("The total number tunnel Failed connection attempts in VPDN tunnels of this tunnel type since last system re-initialization.")


class _CvpdnSystemNotifSessionEnabled_Type(TruthValue):
    """Custom type cvpdnSystemNotifSessionEnabled based on TruthValue"""
    defaultValue = 2


_CvpdnSystemNotifSessionEnabled_Type.__name__ = "TruthValue"
_CvpdnSystemNotifSessionEnabled_Object = MibScalar
cvpdnSystemNotifSessionEnabled = _CvpdnSystemNotifSessionEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 1, 5),
    _CvpdnSystemNotifSessionEnabled_Type()
)
cvpdnSystemNotifSessionEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSystemNotifSessionEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSystemNotifSessionEnabled.setDescription("Indicates whether Layer 2 VPN session notifications are enabled.")


class _CvpdnSystemClearSessions_Type(Integer32):
    """Custom type cvpdnSystemClearSessions based on Integer32"""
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
          ("all", 2),
          ("l2f", 3),
          ("l2tp", 4),
          ("pptp", 5))
    )


_CvpdnSystemClearSessions_Type.__name__ = "Integer32"
_CvpdnSystemClearSessions_Object = MibScalar
cvpdnSystemClearSessions = _CvpdnSystemClearSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 1, 6),
    _CvpdnSystemClearSessions_Type()
)
cvpdnSystemClearSessions.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvpdnSystemClearSessions.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSystemClearSessions.setDescription("Clears all the sessions in a given tunnel type. When reading this object, the value of 'none' will always be returned. When setting these values, the following operations will be performed: none: no operation. all: clears all the sessions in all the tunnels. l2f: clears all the L2F sessions. l2tp: clears all the L2TP sessions. pptp: clears all the PPTP sessions.")
_CvpdnTunnelInfo_ObjectIdentity = ObjectIdentity
cvpdnTunnelInfo = _CvpdnTunnelInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 2)
)
_CvpdnTunnelTable_Object = MibTable
cvpdnTunnelTable = _CvpdnTunnelTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cvpdnTunnelTable.setStatus("obsolete")
if mibBuilder.loadTexts:
    cvpdnTunnelTable.setDescription("Table of information about the active VPDN tunnels.")
_CvpdnTunnelEntry_Object = MibTableRow
cvpdnTunnelEntry = _CvpdnTunnelEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 2, 1, 1)
)
cvpdnTunnelEntry.setIndexNames(
    (0, "CISCO-VPDN-MGMT-MIB", "cvpdnTunnelTunnelId"),
)
if mibBuilder.loadTexts:
    cvpdnTunnelEntry.setStatus("obsolete")
if mibBuilder.loadTexts:
    cvpdnTunnelEntry.setDescription("An entry in the table, containing information about a single active VPDN tunnel.")
_CvpdnTunnelTunnelId_Type = Unsigned32
_CvpdnTunnelTunnelId_Object = MibTableColumn
cvpdnTunnelTunnelId = _CvpdnTunnelTunnelId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 2, 1, 1, 1),
    _CvpdnTunnelTunnelId_Type()
)
cvpdnTunnelTunnelId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cvpdnTunnelTunnelId.setStatus("obsolete")
if mibBuilder.loadTexts:
    cvpdnTunnelTunnelId.setDescription("The Tunnel ID of an active VPDN tunnel. If it is the instigator of the tunnel, the ID is the HGW/LNS tunnel ID, otherwise it is the NAS/LAC tunnel ID.")
_CvpdnTunnelRemoteTunnelId_Type = Unsigned32
_CvpdnTunnelRemoteTunnelId_Object = MibTableColumn
cvpdnTunnelRemoteTunnelId = _CvpdnTunnelRemoteTunnelId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 2, 1, 1, 2),
    _CvpdnTunnelRemoteTunnelId_Type()
)
cvpdnTunnelRemoteTunnelId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelRemoteTunnelId.setStatus("obsolete")
if mibBuilder.loadTexts:
    cvpdnTunnelRemoteTunnelId.setDescription("The remote Tunnel ID of an active VPDN tunnel. If it is the instigator of the tunnel, the ID is the NAS/LAC tunnel ID, otherwise it is the HGW/LNS tunnel ID.")


class _CvpdnTunnelLocalName_Type(DisplayString):
    """Custom type cvpdnTunnelLocalName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CvpdnTunnelLocalName_Type.__name__ = "DisplayString"
_CvpdnTunnelLocalName_Object = MibTableColumn
cvpdnTunnelLocalName = _CvpdnTunnelLocalName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 2, 1, 1, 3),
    _CvpdnTunnelLocalName_Type()
)
cvpdnTunnelLocalName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelLocalName.setStatus("obsolete")
if mibBuilder.loadTexts:
    cvpdnTunnelLocalName.setDescription("The local name of an active VPDN tunnel. It will be the NAS/LAC name of the tunnel if the router serves as the NAS/LAC, or the HGW/LNS name of the tunnel if the system serves as the home gateway. Typically, the local name is the configured host name of the router.")


class _CvpdnTunnelRemoteName_Type(DisplayString):
    """Custom type cvpdnTunnelRemoteName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CvpdnTunnelRemoteName_Type.__name__ = "DisplayString"
_CvpdnTunnelRemoteName_Object = MibTableColumn
cvpdnTunnelRemoteName = _CvpdnTunnelRemoteName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 2, 1, 1, 4),
    _CvpdnTunnelRemoteName_Type()
)
cvpdnTunnelRemoteName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelRemoteName.setStatus("obsolete")
if mibBuilder.loadTexts:
    cvpdnTunnelRemoteName.setDescription("The remote name of an active VPDN tunnel. It will be the home gateway name of the tunnel if the system is a NAS/LAC, or the NAS/LAC name of the tunnel if the system serves as the home gateway.")


class _CvpdnTunnelRemoteEndpointName_Type(DisplayString):
    """Custom type cvpdnTunnelRemoteEndpointName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CvpdnTunnelRemoteEndpointName_Type.__name__ = "DisplayString"
_CvpdnTunnelRemoteEndpointName_Object = MibTableColumn
cvpdnTunnelRemoteEndpointName = _CvpdnTunnelRemoteEndpointName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 2, 1, 1, 5),
    _CvpdnTunnelRemoteEndpointName_Type()
)
cvpdnTunnelRemoteEndpointName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelRemoteEndpointName.setStatus("obsolete")
if mibBuilder.loadTexts:
    cvpdnTunnelRemoteEndpointName.setDescription("The remote end point name of an active VPDN tunnel. This name is either the domain name or the DNIS that this tunnel is projected with.")
_CvpdnTunnelLocalInitConnection_Type = TruthValue
_CvpdnTunnelLocalInitConnection_Object = MibTableColumn
cvpdnTunnelLocalInitConnection = _CvpdnTunnelLocalInitConnection_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 2, 1, 1, 6),
    _CvpdnTunnelLocalInitConnection_Type()
)
cvpdnTunnelLocalInitConnection.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelLocalInitConnection.setStatus("obsolete")
if mibBuilder.loadTexts:
    cvpdnTunnelLocalInitConnection.setDescription("This object indicates whether the tunnel was generated locally or not.")


class _CvpdnTunnelOrigCause_Type(Integer32):
    """Custom type cvpdnTunnelOrigCause based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("domain", 1),
          ("dnis", 2),
          ("stack", 3))
    )


_CvpdnTunnelOrigCause_Type.__name__ = "Integer32"
_CvpdnTunnelOrigCause_Object = MibTableColumn
cvpdnTunnelOrigCause = _CvpdnTunnelOrigCause_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 2, 1, 1, 7),
    _CvpdnTunnelOrigCause_Type()
)
cvpdnTunnelOrigCause.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelOrigCause.setStatus("obsolete")
if mibBuilder.loadTexts:
    cvpdnTunnelOrigCause.setDescription("The cause which originated an active VPDN tunnel. The tunnel can be projected via domain name, DNIS or a stack group (SGBP).")


class _CvpdnTunnelState_Type(Integer32):
    """Custom type cvpdnTunnelState based on Integer32"""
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
        *(("unknown", 1),
          ("opening", 2),
          ("open", 3),
          ("closing", 4))
    )


_CvpdnTunnelState_Type.__name__ = "Integer32"
_CvpdnTunnelState_Object = MibTableColumn
cvpdnTunnelState = _CvpdnTunnelState_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 2, 1, 1, 8),
    _CvpdnTunnelState_Type()
)
cvpdnTunnelState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelState.setStatus("obsolete")
if mibBuilder.loadTexts:
    cvpdnTunnelState.setDescription("The current state of an active VPDN tunnel. Each state code is explained below: unknown: The current state of the tunnel is unknown. opening: The tunnel has just been instigated and is pending for a remote end reply to complete the process. open: The tunnel is active. closing: The tunnel has just been shut down and is pending for the remote end to reply to complete the process.")
_CvpdnTunnelActiveSessions_Type = Gauge32
_CvpdnTunnelActiveSessions_Object = MibTableColumn
cvpdnTunnelActiveSessions = _CvpdnTunnelActiveSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 2, 1, 1, 9),
    _CvpdnTunnelActiveSessions_Type()
)
cvpdnTunnelActiveSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelActiveSessions.setStatus("obsolete")
if mibBuilder.loadTexts:
    cvpdnTunnelActiveSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    cvpdnTunnelActiveSessions.setDescription("The total number of active session currently in the tunnel.")
_CvpdnTunnelDeniedUsers_Type = Counter32
_CvpdnTunnelDeniedUsers_Object = MibTableColumn
cvpdnTunnelDeniedUsers = _CvpdnTunnelDeniedUsers_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 2, 1, 1, 10),
    _CvpdnTunnelDeniedUsers_Type()
)
cvpdnTunnelDeniedUsers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelDeniedUsers.setStatus("obsolete")
if mibBuilder.loadTexts:
    cvpdnTunnelDeniedUsers.setUnits("calls")
if mibBuilder.loadTexts:
    cvpdnTunnelDeniedUsers.setDescription("A count of the accumulated total of denied users for the tunnel.")
_CvpdnTunnelSoftshut_Type = TruthValue
_CvpdnTunnelSoftshut_Object = MibTableColumn
cvpdnTunnelSoftshut = _CvpdnTunnelSoftshut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 2, 1, 1, 12),
    _CvpdnTunnelSoftshut_Type()
)
cvpdnTunnelSoftshut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelSoftshut.setStatus("obsolete")
if mibBuilder.loadTexts:
    cvpdnTunnelSoftshut.setDescription("A VPDN tunnel can be put into a soft shut state to prevent any new user session to be added. This object specifies whether this tunnel has been soft shut.")


class _CvpdnTunnelNetworkServiceType_Type(Integer32):
    """Custom type cvpdnTunnelNetworkServiceType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            1
        )
    )
    namedValues = NamedValues(
        ("ip", 1)
    )


_CvpdnTunnelNetworkServiceType_Type.__name__ = "Integer32"
_CvpdnTunnelNetworkServiceType_Object = MibTableColumn
cvpdnTunnelNetworkServiceType = _CvpdnTunnelNetworkServiceType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 2, 1, 1, 13),
    _CvpdnTunnelNetworkServiceType_Type()
)
cvpdnTunnelNetworkServiceType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelNetworkServiceType.setStatus("obsolete")
if mibBuilder.loadTexts:
    cvpdnTunnelNetworkServiceType.setDescription("The type of network service used in the active tunnel. For now it is IP only.")
_CvpdnTunnelLocalIpAddress_Type = IpAddress
_CvpdnTunnelLocalIpAddress_Object = MibTableColumn
cvpdnTunnelLocalIpAddress = _CvpdnTunnelLocalIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 2, 1, 1, 14),
    _CvpdnTunnelLocalIpAddress_Type()
)
cvpdnTunnelLocalIpAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelLocalIpAddress.setStatus("obsolete")
if mibBuilder.loadTexts:
    cvpdnTunnelLocalIpAddress.setDescription("The local IP address of the tunnel. This IP address is that of the interface at the local end of the tunnel.")
_CvpdnTunnelSourceIpAddress_Type = IpAddress
_CvpdnTunnelSourceIpAddress_Object = MibTableColumn
cvpdnTunnelSourceIpAddress = _CvpdnTunnelSourceIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 2, 1, 1, 15),
    _CvpdnTunnelSourceIpAddress_Type()
)
cvpdnTunnelSourceIpAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelSourceIpAddress.setStatus("obsolete")
if mibBuilder.loadTexts:
    cvpdnTunnelSourceIpAddress.setReference("The Stack Group Biding Protocol (SGBP), United States Patent 6073176")
if mibBuilder.loadTexts:
    cvpdnTunnelSourceIpAddress.setDescription("The source IP address of the tunnel. This IP address is the user configurable IP address for Stack Group Biding Protocol (SGBP) via the CLI command: vpdn source-ip")
_CvpdnTunnelRemoteIpAddress_Type = IpAddress
_CvpdnTunnelRemoteIpAddress_Object = MibTableColumn
cvpdnTunnelRemoteIpAddress = _CvpdnTunnelRemoteIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 2, 1, 1, 16),
    _CvpdnTunnelRemoteIpAddress_Type()
)
cvpdnTunnelRemoteIpAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelRemoteIpAddress.setStatus("obsolete")
if mibBuilder.loadTexts:
    cvpdnTunnelRemoteIpAddress.setDescription("The remote IP address of the tunnel. This IP address is that of the interface at the remote end of the tunnel.")
_CvpdnTunnelAttrTable_Object = MibTable
cvpdnTunnelAttrTable = _CvpdnTunnelAttrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cvpdnTunnelAttrTable.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnTunnelAttrTable.setDescription("Table of information about the active VPDN tunnels. An entry is added to the table when a new tunnel is initiated and removed from the table when the tunnel is terminated.")
_CvpdnTunnelAttrEntry_Object = MibTableRow
cvpdnTunnelAttrEntry = _CvpdnTunnelAttrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 2, 2, 1)
)
cvpdnTunnelAttrEntry.setIndexNames(
    (0, "CISCO-VPDN-MGMT-MIB", "cvpdnSystemTunnelType"),
    (0, "CISCO-VPDN-MGMT-MIB", "cvpdnTunnelAttrTunnelId"),
)
if mibBuilder.loadTexts:
    cvpdnTunnelAttrEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnTunnelAttrEntry.setDescription("An entry in the table, containing information about a single active VPDN tunnel.")


class _CvpdnTunnelAttrTunnelId_Type(Integer32):
    """Custom type cvpdnTunnelAttrTunnelId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CvpdnTunnelAttrTunnelId_Type.__name__ = "Integer32"
_CvpdnTunnelAttrTunnelId_Object = MibTableColumn
cvpdnTunnelAttrTunnelId = _CvpdnTunnelAttrTunnelId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 2, 2, 1, 1),
    _CvpdnTunnelAttrTunnelId_Type()
)
cvpdnTunnelAttrTunnelId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cvpdnTunnelAttrTunnelId.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnTunnelAttrTunnelId.setDescription("The Tunnel ID of an active VPDN tunnel. If this end is the instigator of the tunnel, the ID is the TS tunnel ID, otherwise it is the NAS tunnel ID. Two distinct tunnels with the same tunnel ID may exist, but with different tunnel types. ")


class _CvpdnTunnelAttrRemoteTunnelId_Type(Integer32):
    """Custom type cvpdnTunnelAttrRemoteTunnelId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CvpdnTunnelAttrRemoteTunnelId_Type.__name__ = "Integer32"
_CvpdnTunnelAttrRemoteTunnelId_Object = MibTableColumn
cvpdnTunnelAttrRemoteTunnelId = _CvpdnTunnelAttrRemoteTunnelId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 2, 2, 1, 2),
    _CvpdnTunnelAttrRemoteTunnelId_Type()
)
cvpdnTunnelAttrRemoteTunnelId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelAttrRemoteTunnelId.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnTunnelAttrRemoteTunnelId.setDescription("The remote Tunnel ID of an active VPDN tunnel. If this end is the instigator of the tunnel, the ID is the NAS tunnel ID, otherwise it is the TS tunnel ID.")


class _CvpdnTunnelAttrLocalName_Type(DisplayString):
    """Custom type cvpdnTunnelAttrLocalName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CvpdnTunnelAttrLocalName_Type.__name__ = "DisplayString"
_CvpdnTunnelAttrLocalName_Object = MibTableColumn
cvpdnTunnelAttrLocalName = _CvpdnTunnelAttrLocalName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 2, 2, 1, 3),
    _CvpdnTunnelAttrLocalName_Type()
)
cvpdnTunnelAttrLocalName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelAttrLocalName.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnTunnelAttrLocalName.setDescription("The local name of an active VPDN tunnel. It will be the NAS name of the tunnel if the system serves as the NAS, or the TS name of the tunnel if the system serves as the tunnel server. Typically, the local name is the configured host name of the system.")


class _CvpdnTunnelAttrRemoteName_Type(DisplayString):
    """Custom type cvpdnTunnelAttrRemoteName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CvpdnTunnelAttrRemoteName_Type.__name__ = "DisplayString"
_CvpdnTunnelAttrRemoteName_Object = MibTableColumn
cvpdnTunnelAttrRemoteName = _CvpdnTunnelAttrRemoteName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 2, 2, 1, 4),
    _CvpdnTunnelAttrRemoteName_Type()
)
cvpdnTunnelAttrRemoteName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelAttrRemoteName.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnTunnelAttrRemoteName.setDescription("The remote name of an active VPDN tunnel. It will be the tunnel server name of the tunnel if the system is a NAS, or the NAS name of the tunnel if the system serves as the tunnel server.")


class _CvpdnTunnelAttrRemoteEndpointName_Type(DisplayString):
    """Custom type cvpdnTunnelAttrRemoteEndpointName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CvpdnTunnelAttrRemoteEndpointName_Type.__name__ = "DisplayString"
_CvpdnTunnelAttrRemoteEndpointName_Object = MibTableColumn
cvpdnTunnelAttrRemoteEndpointName = _CvpdnTunnelAttrRemoteEndpointName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 2, 2, 1, 5),
    _CvpdnTunnelAttrRemoteEndpointName_Type()
)
cvpdnTunnelAttrRemoteEndpointName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelAttrRemoteEndpointName.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnTunnelAttrRemoteEndpointName.setDescription("The remote end point name of an active VPDN tunnel. This name is either the domain name or the DNIS that this tunnel is projected with.")
_CvpdnTunnelAttrLocalInitConnection_Type = TruthValue
_CvpdnTunnelAttrLocalInitConnection_Object = MibTableColumn
cvpdnTunnelAttrLocalInitConnection = _CvpdnTunnelAttrLocalInitConnection_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 2, 2, 1, 6),
    _CvpdnTunnelAttrLocalInitConnection_Type()
)
cvpdnTunnelAttrLocalInitConnection.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelAttrLocalInitConnection.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnTunnelAttrLocalInitConnection.setDescription("This object indicates whether the tunnel was originated locally or not. If it's true, the tunnel was originated locally.")


class _CvpdnTunnelAttrOrigCause_Type(Integer32):
    """Custom type cvpdnTunnelAttrOrigCause based on Integer32"""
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
        *(("domain", 1),
          ("dnis", 2),
          ("stack", 3),
          ("xconnect", 4))
    )


_CvpdnTunnelAttrOrigCause_Type.__name__ = "Integer32"
_CvpdnTunnelAttrOrigCause_Object = MibTableColumn
cvpdnTunnelAttrOrigCause = _CvpdnTunnelAttrOrigCause_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 2, 2, 1, 7),
    _CvpdnTunnelAttrOrigCause_Type()
)
cvpdnTunnelAttrOrigCause.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelAttrOrigCause.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnTunnelAttrOrigCause.setDescription("The cause which originated an active VPDN tunnel. The tunnel can be projected via domain name, DNIS, stack group, or L2 Xconnect.")


class _CvpdnTunnelAttrState_Type(Integer32):
    """Custom type cvpdnTunnelAttrState based on Integer32"""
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
              17,
              18)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("l2fOpening", 2),
          ("l2fOpenWait", 3),
          ("l2fOpen", 4),
          ("l2fClosing", 5),
          ("l2fCloseWait", 6),
          ("l2tpIdle", 7),
          ("l2tpWaitCtlReply", 8),
          ("l2tpEstablished", 9),
          ("l2tpShuttingDown", 10),
          ("l2tpNoSessionLeft", 11),
          ("pptpIdle", 12),
          ("pptpWaitConnect", 13),
          ("pptpWaitCtlRequest", 14),
          ("pptpWaitCtlReply", 15),
          ("pptpEstablished", 16),
          ("pptpWaitStopReply", 17),
          ("pptpTerminal", 18))
    )


_CvpdnTunnelAttrState_Type.__name__ = "Integer32"
_CvpdnTunnelAttrState_Object = MibTableColumn
cvpdnTunnelAttrState = _CvpdnTunnelAttrState_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 2, 2, 1, 8),
    _CvpdnTunnelAttrState_Type()
)
cvpdnTunnelAttrState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelAttrState.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnTunnelAttrState.setDescription("The current state of an active VPDN tunnel. Tunnels of type l2f will have states with the 'l2f' prefix. Tunnels of type l2tp will have states with the 'l2tp' prefix. Tunnels of type pptp will have states with the 'pptp' prefix. Each state code is explained below: unknown: The current state of the tunnel is unknown. l2fOpening: The tunnel has just been initiated and is pending for a remote end reply to complete the process. l2fOpenWait: This end received a tunnel open request from the remote end and is waiting for the tunnel to be established. l2fOpen: The tunnel is active. l2fClosing: This end received a tunnel close request. l2fCloseWait: The tunnel has just been shut down and is pending for the remote end to reply to complete the process. l2tpIdle: No tunnel is initiated yet. l2tpWaitCtlReply: The tunnel has been initiated and is pending for a remote end reply to complete the process. l2tpEstablished: The tunnel is active. l2tpShuttingDown: The tunnel is in progress of shutting down. l2tpNoSessionLeft: There is no session left in the tunnel. pptpIdle: No tunnel is initiated yet. pptpWaitConnect: The tunnel is waiting for a TCP connection. pptpWaitCtlRequest: The tunnel has been initiated and is pending for a remote end request. pptpWaitCtlReply: The tunnel has been initiated and is pending for a remote end reply. pptpEstablished: The tunnel is active. pptpWaitStopReply: The tunnel is being shut down and is pending for a remote end reply. pptpTerminal: The tunnel has been shut down.")
_CvpdnTunnelAttrActiveSessions_Type = Gauge32
_CvpdnTunnelAttrActiveSessions_Object = MibTableColumn
cvpdnTunnelAttrActiveSessions = _CvpdnTunnelAttrActiveSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 2, 2, 1, 9),
    _CvpdnTunnelAttrActiveSessions_Type()
)
cvpdnTunnelAttrActiveSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelAttrActiveSessions.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnTunnelAttrActiveSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    cvpdnTunnelAttrActiveSessions.setDescription("The total number of active session currently in the tunnel.")
_CvpdnTunnelAttrDeniedUsers_Type = Counter32
_CvpdnTunnelAttrDeniedUsers_Object = MibTableColumn
cvpdnTunnelAttrDeniedUsers = _CvpdnTunnelAttrDeniedUsers_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 2, 2, 1, 10),
    _CvpdnTunnelAttrDeniedUsers_Type()
)
cvpdnTunnelAttrDeniedUsers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelAttrDeniedUsers.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnTunnelAttrDeniedUsers.setUnits("calls")
if mibBuilder.loadTexts:
    cvpdnTunnelAttrDeniedUsers.setDescription("A count of the accumulated total of denied users for the tunnel.")
_CvpdnTunnelAttrSoftshut_Type = TruthValue
_CvpdnTunnelAttrSoftshut_Object = MibTableColumn
cvpdnTunnelAttrSoftshut = _CvpdnTunnelAttrSoftshut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 2, 2, 1, 11),
    _CvpdnTunnelAttrSoftshut_Type()
)
cvpdnTunnelAttrSoftshut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelAttrSoftshut.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnTunnelAttrSoftshut.setDescription("A VPDN tunnel can be put into a soft shut state to prevent any new session to be added. This object specifies whether this tunnel has been soft shut. If its true, it has been soft shut.")


class _CvpdnTunnelAttrNetworkServiceType_Type(Integer32):
    """Custom type cvpdnTunnelAttrNetworkServiceType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            1
        )
    )
    namedValues = NamedValues(
        ("ip", 1)
    )


_CvpdnTunnelAttrNetworkServiceType_Type.__name__ = "Integer32"
_CvpdnTunnelAttrNetworkServiceType_Object = MibTableColumn
cvpdnTunnelAttrNetworkServiceType = _CvpdnTunnelAttrNetworkServiceType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 2, 2, 1, 12),
    _CvpdnTunnelAttrNetworkServiceType_Type()
)
cvpdnTunnelAttrNetworkServiceType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelAttrNetworkServiceType.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnTunnelAttrNetworkServiceType.setDescription("The type of network service used in the active tunnel.")
_CvpdnTunnelAttrLocalIpAddress_Type = IpAddress
_CvpdnTunnelAttrLocalIpAddress_Object = MibTableColumn
cvpdnTunnelAttrLocalIpAddress = _CvpdnTunnelAttrLocalIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 2, 2, 1, 13),
    _CvpdnTunnelAttrLocalIpAddress_Type()
)
cvpdnTunnelAttrLocalIpAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelAttrLocalIpAddress.setStatus("deprecated")
if mibBuilder.loadTexts:
    cvpdnTunnelAttrLocalIpAddress.setDescription("The local IP address of the tunnel. This IP address is that of the interface at the local end of the tunnel.")
_CvpdnTunnelAttrSourceIpAddress_Type = IpAddress
_CvpdnTunnelAttrSourceIpAddress_Object = MibTableColumn
cvpdnTunnelAttrSourceIpAddress = _CvpdnTunnelAttrSourceIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 2, 2, 1, 14),
    _CvpdnTunnelAttrSourceIpAddress_Type()
)
cvpdnTunnelAttrSourceIpAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelAttrSourceIpAddress.setStatus("deprecated")
if mibBuilder.loadTexts:
    cvpdnTunnelAttrSourceIpAddress.setReference("The Stack Group Biding Protocol (SGBP), United States Patent 6073176")
if mibBuilder.loadTexts:
    cvpdnTunnelAttrSourceIpAddress.setDescription("The source IP address of the tunnel. This IP address is the user configurable IP address for Stack Group Biding Protocol.")
_CvpdnTunnelAttrRemoteIpAddress_Type = IpAddress
_CvpdnTunnelAttrRemoteIpAddress_Object = MibTableColumn
cvpdnTunnelAttrRemoteIpAddress = _CvpdnTunnelAttrRemoteIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 2, 2, 1, 15),
    _CvpdnTunnelAttrRemoteIpAddress_Type()
)
cvpdnTunnelAttrRemoteIpAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelAttrRemoteIpAddress.setStatus("deprecated")
if mibBuilder.loadTexts:
    cvpdnTunnelAttrRemoteIpAddress.setDescription("The remote IP address of the tunnel. This IP address is that of the interface at the remote end of the tunnel.")
_CvpdnTunnelAttrLocalInetAddressType_Type = InetAddressType
_CvpdnTunnelAttrLocalInetAddressType_Object = MibTableColumn
cvpdnTunnelAttrLocalInetAddressType = _CvpdnTunnelAttrLocalInetAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 2, 2, 1, 16),
    _CvpdnTunnelAttrLocalInetAddressType_Type()
)
cvpdnTunnelAttrLocalInetAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelAttrLocalInetAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnTunnelAttrLocalInetAddressType.setDescription("Indicates the type of address contained in cvpdnTunnelAttrLocalInetAddress")
_CvpdnTunnelAttrLocalInetAddress_Type = InetAddress
_CvpdnTunnelAttrLocalInetAddress_Object = MibTableColumn
cvpdnTunnelAttrLocalInetAddress = _CvpdnTunnelAttrLocalInetAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 2, 2, 1, 17),
    _CvpdnTunnelAttrLocalInetAddress_Type()
)
cvpdnTunnelAttrLocalInetAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelAttrLocalInetAddress.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnTunnelAttrLocalInetAddress.setDescription("The local IP address of the tunnel. This IP address is that of the interface at the local end of the tunnel. The type of this address is determined by the value of cvpdnTunnelAttrLocalInetAddressType.")
_CvpdnTunnelAttrSourceInetAddressType_Type = InetAddressType
_CvpdnTunnelAttrSourceInetAddressType_Object = MibTableColumn
cvpdnTunnelAttrSourceInetAddressType = _CvpdnTunnelAttrSourceInetAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 2, 2, 1, 18),
    _CvpdnTunnelAttrSourceInetAddressType_Type()
)
cvpdnTunnelAttrSourceInetAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelAttrSourceInetAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnTunnelAttrSourceInetAddressType.setDescription("Indicates the type of address contained in cvpdnTunnelAttrSourceInetAddress")
_CvpdnTunnelAttrSourceInetAddress_Type = InetAddress
_CvpdnTunnelAttrSourceInetAddress_Object = MibTableColumn
cvpdnTunnelAttrSourceInetAddress = _CvpdnTunnelAttrSourceInetAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 2, 2, 1, 19),
    _CvpdnTunnelAttrSourceInetAddress_Type()
)
cvpdnTunnelAttrSourceInetAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelAttrSourceInetAddress.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnTunnelAttrSourceInetAddress.setReference("The Stack Group Biding Protocol (SGBP), United States Patent 6073176")
if mibBuilder.loadTexts:
    cvpdnTunnelAttrSourceInetAddress.setDescription("The source IP address of the tunnel. This IP address is the user configurable IP address for Stack Group Biding Protocol. The type of this address is determined by the value of cvpdnTunnelAttrSourceInetAddressType.")
_CvpdnTunnelAttrRemoteInetAddressType_Type = InetAddressType
_CvpdnTunnelAttrRemoteInetAddressType_Object = MibTableColumn
cvpdnTunnelAttrRemoteInetAddressType = _CvpdnTunnelAttrRemoteInetAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 2, 2, 1, 20),
    _CvpdnTunnelAttrRemoteInetAddressType_Type()
)
cvpdnTunnelAttrRemoteInetAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelAttrRemoteInetAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnTunnelAttrRemoteInetAddressType.setDescription("Indicates the type of address contained in cvpdnTunnelAttrRemoteInetAddress")
_CvpdnTunnelAttrRemoteInetAddress_Type = InetAddress
_CvpdnTunnelAttrRemoteInetAddress_Object = MibTableColumn
cvpdnTunnelAttrRemoteInetAddress = _CvpdnTunnelAttrRemoteInetAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 2, 2, 1, 21),
    _CvpdnTunnelAttrRemoteInetAddress_Type()
)
cvpdnTunnelAttrRemoteInetAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelAttrRemoteInetAddress.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnTunnelAttrRemoteInetAddress.setDescription("The remote IP address of the tunnel. This IP address is that of the interface at the remote end of the tunnel. The type of this address is determined by the value of cvpdnTunnelAttrRemoteInetAddressType.")
_CvpdnTunnelSessionInfo_ObjectIdentity = ObjectIdentity
cvpdnTunnelSessionInfo = _CvpdnTunnelSessionInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 3)
)
_CvpdnTunnelSessionTable_Object = MibTable
cvpdnTunnelSessionTable = _CvpdnTunnelSessionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cvpdnTunnelSessionTable.setStatus("obsolete")
if mibBuilder.loadTexts:
    cvpdnTunnelSessionTable.setDescription("Table of information about individual user sessions within the active tunnels. Entry is added to the table when new user session is initiated and be removed from the table when the user session is terminated.")
_CvpdnTunnelSessionEntry_Object = MibTableRow
cvpdnTunnelSessionEntry = _CvpdnTunnelSessionEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 3, 1, 1)
)
cvpdnTunnelSessionEntry.setIndexNames(
    (0, "CISCO-VPDN-MGMT-MIB", "cvpdnTunnelTunnelId"),
    (0, "CISCO-VPDN-MGMT-MIB", "cvpdnTunnelSessionId"),
)
if mibBuilder.loadTexts:
    cvpdnTunnelSessionEntry.setStatus("obsolete")
if mibBuilder.loadTexts:
    cvpdnTunnelSessionEntry.setDescription("An entry in the table, containing information about a single user session within the tunnel.")
_CvpdnTunnelSessionId_Type = Unsigned32
_CvpdnTunnelSessionId_Object = MibTableColumn
cvpdnTunnelSessionId = _CvpdnTunnelSessionId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 3, 1, 1, 1),
    _CvpdnTunnelSessionId_Type()
)
cvpdnTunnelSessionId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cvpdnTunnelSessionId.setStatus("obsolete")
if mibBuilder.loadTexts:
    cvpdnTunnelSessionId.setDescription("The ID of an active VPDN tunnel user session.")


class _CvpdnTunnelSessionUserName_Type(DisplayString):
    """Custom type cvpdnTunnelSessionUserName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CvpdnTunnelSessionUserName_Type.__name__ = "DisplayString"
_CvpdnTunnelSessionUserName_Object = MibTableColumn
cvpdnTunnelSessionUserName = _CvpdnTunnelSessionUserName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 3, 1, 1, 2),
    _CvpdnTunnelSessionUserName_Type()
)
cvpdnTunnelSessionUserName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelSessionUserName.setStatus("obsolete")
if mibBuilder.loadTexts:
    cvpdnTunnelSessionUserName.setDescription("The name of the user of the user session.")


class _CvpdnTunnelSessionState_Type(Integer32):
    """Custom type cvpdnTunnelSessionState based on Integer32"""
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
        *(("unknown", 1),
          ("opening", 2),
          ("open", 3),
          ("closing", 4),
          ("waitingForTunnel", 5))
    )


_CvpdnTunnelSessionState_Type.__name__ = "Integer32"
_CvpdnTunnelSessionState_Object = MibTableColumn
cvpdnTunnelSessionState = _CvpdnTunnelSessionState_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 3, 1, 1, 3),
    _CvpdnTunnelSessionState_Type()
)
cvpdnTunnelSessionState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelSessionState.setStatus("obsolete")
if mibBuilder.loadTexts:
    cvpdnTunnelSessionState.setDescription("The current state of an active user session. Each state code is explained below: unknown: The current state of the tunnel's session is unknown. opening: The user session has just been initiated through a tunnel and is pending for the remote end reply to complete the process. open: The user session is active. closing: The user session has just been closed and is pending for the remote end reply to complete the process. waitingForTunnel: The user session is in this state when the tunnel which this session is going through is still in CLOSED state. It waits for the tunnel to become OPEN before the session is allow to be fully established.")
_CvpdnTunnelSessionCallDuration_Type = TimeTicks
_CvpdnTunnelSessionCallDuration_Object = MibTableColumn
cvpdnTunnelSessionCallDuration = _CvpdnTunnelSessionCallDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 3, 1, 1, 4),
    _CvpdnTunnelSessionCallDuration_Type()
)
cvpdnTunnelSessionCallDuration.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelSessionCallDuration.setStatus("obsolete")
if mibBuilder.loadTexts:
    cvpdnTunnelSessionCallDuration.setDescription("This object specifies the call duration of the current active user session in value of system uptime.")
_CvpdnTunnelSessionPacketsOut_Type = Counter32
_CvpdnTunnelSessionPacketsOut_Object = MibTableColumn
cvpdnTunnelSessionPacketsOut = _CvpdnTunnelSessionPacketsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 3, 1, 1, 5),
    _CvpdnTunnelSessionPacketsOut_Type()
)
cvpdnTunnelSessionPacketsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelSessionPacketsOut.setStatus("obsolete")
if mibBuilder.loadTexts:
    cvpdnTunnelSessionPacketsOut.setUnits("packets")
if mibBuilder.loadTexts:
    cvpdnTunnelSessionPacketsOut.setDescription("The total number of output packets through this active user session.")
_CvpdnTunnelSessionBytesOut_Type = Counter32
_CvpdnTunnelSessionBytesOut_Object = MibTableColumn
cvpdnTunnelSessionBytesOut = _CvpdnTunnelSessionBytesOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 3, 1, 1, 6),
    _CvpdnTunnelSessionBytesOut_Type()
)
cvpdnTunnelSessionBytesOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelSessionBytesOut.setStatus("obsolete")
if mibBuilder.loadTexts:
    cvpdnTunnelSessionBytesOut.setUnits("bytes")
if mibBuilder.loadTexts:
    cvpdnTunnelSessionBytesOut.setDescription("The total number of output bytes through this active user session.")
_CvpdnTunnelSessionPacketsIn_Type = Counter32
_CvpdnTunnelSessionPacketsIn_Object = MibTableColumn
cvpdnTunnelSessionPacketsIn = _CvpdnTunnelSessionPacketsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 3, 1, 1, 7),
    _CvpdnTunnelSessionPacketsIn_Type()
)
cvpdnTunnelSessionPacketsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelSessionPacketsIn.setStatus("obsolete")
if mibBuilder.loadTexts:
    cvpdnTunnelSessionPacketsIn.setUnits("packets")
if mibBuilder.loadTexts:
    cvpdnTunnelSessionPacketsIn.setDescription("The total number of input packets through this active user session.")
_CvpdnTunnelSessionBytesIn_Type = Counter32
_CvpdnTunnelSessionBytesIn_Object = MibTableColumn
cvpdnTunnelSessionBytesIn = _CvpdnTunnelSessionBytesIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 3, 1, 1, 8),
    _CvpdnTunnelSessionBytesIn_Type()
)
cvpdnTunnelSessionBytesIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelSessionBytesIn.setStatus("obsolete")
if mibBuilder.loadTexts:
    cvpdnTunnelSessionBytesIn.setUnits("bytes")
if mibBuilder.loadTexts:
    cvpdnTunnelSessionBytesIn.setDescription("The total number of input bytes through this active user session.")


class _CvpdnTunnelSessionDeviceType_Type(Integer32):
    """Custom type cvpdnTunnelSessionDeviceType based on Integer32"""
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
              8)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("asyncInternalModem", 2),
          ("async", 3),
          ("bchan", 4),
          ("sync", 5),
          ("virtualAccess", 6),
          ("xdsl", 7),
          ("cable", 8))
    )


_CvpdnTunnelSessionDeviceType_Type.__name__ = "Integer32"
_CvpdnTunnelSessionDeviceType_Object = MibTableColumn
cvpdnTunnelSessionDeviceType = _CvpdnTunnelSessionDeviceType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 3, 1, 1, 9),
    _CvpdnTunnelSessionDeviceType_Type()
)
cvpdnTunnelSessionDeviceType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelSessionDeviceType.setStatus("obsolete")
if mibBuilder.loadTexts:
    cvpdnTunnelSessionDeviceType.setDescription("The type of physical devices that this user session is attached to for the local end of the tunnel. The meaning of each device type is explained below: other: Any device that has not been defined. asyncInternalModem: Modem Pool device of an access server. async: A regular asynchronous serial interface. sync: A regular synchronous serial interface. bchan: An ISDN call. xdsl: Future application with xDSL devices. cable: Future application with Cable modem devices.")
_CvpdnTunnelSessionDeviceCallerId_Type = DisplayString
_CvpdnTunnelSessionDeviceCallerId_Object = MibTableColumn
cvpdnTunnelSessionDeviceCallerId = _CvpdnTunnelSessionDeviceCallerId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 3, 1, 1, 10),
    _CvpdnTunnelSessionDeviceCallerId_Type()
)
cvpdnTunnelSessionDeviceCallerId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelSessionDeviceCallerId.setStatus("obsolete")
if mibBuilder.loadTexts:
    cvpdnTunnelSessionDeviceCallerId.setDescription("The incoming caller identification of the user. It is the originating number that called into the device that initiates the user session. This object can be empty since not all dial device can provide caller ID information.")
_CvpdnTunnelSessionDevicePhyId_Type = InterfaceIndexOrZero
_CvpdnTunnelSessionDevicePhyId_Object = MibTableColumn
cvpdnTunnelSessionDevicePhyId = _CvpdnTunnelSessionDevicePhyId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 3, 1, 1, 11),
    _CvpdnTunnelSessionDevicePhyId_Type()
)
cvpdnTunnelSessionDevicePhyId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelSessionDevicePhyId.setStatus("obsolete")
if mibBuilder.loadTexts:
    cvpdnTunnelSessionDevicePhyId.setDescription("The device ID of the physical interface for the user session. The object is the the interface index which points to the ifTable. For virtual interface that is not in the ifTable, it will have zero value.")
_CvpdnTunnelSessionMultilink_Type = TruthValue
_CvpdnTunnelSessionMultilink_Object = MibTableColumn
cvpdnTunnelSessionMultilink = _CvpdnTunnelSessionMultilink_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 3, 1, 1, 12),
    _CvpdnTunnelSessionMultilink_Type()
)
cvpdnTunnelSessionMultilink.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelSessionMultilink.setStatus("obsolete")
if mibBuilder.loadTexts:
    cvpdnTunnelSessionMultilink.setDescription("This object indicates whether the session is part of a multilink or not.")
_CvpdnTunnelSessionModemSlotIndex_Type = Unsigned32
_CvpdnTunnelSessionModemSlotIndex_Object = MibTableColumn
cvpdnTunnelSessionModemSlotIndex = _CvpdnTunnelSessionModemSlotIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 3, 1, 1, 13),
    _CvpdnTunnelSessionModemSlotIndex_Type()
)
cvpdnTunnelSessionModemSlotIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelSessionModemSlotIndex.setStatus("obsolete")
if mibBuilder.loadTexts:
    cvpdnTunnelSessionModemSlotIndex.setDescription("The Modem Pool database slot index if it is associated with this user session. Only a session with device of type asyncInternalModem will have a valid value for this object.")
_CvpdnTunnelSessionModemPortIndex_Type = Unsigned32
_CvpdnTunnelSessionModemPortIndex_Object = MibTableColumn
cvpdnTunnelSessionModemPortIndex = _CvpdnTunnelSessionModemPortIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 3, 1, 1, 14),
    _CvpdnTunnelSessionModemPortIndex_Type()
)
cvpdnTunnelSessionModemPortIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelSessionModemPortIndex.setStatus("obsolete")
if mibBuilder.loadTexts:
    cvpdnTunnelSessionModemPortIndex.setDescription("The Modem Pool database port index if it is associated with this user session. Only a session with a device of type asyncInternalModem will have a valid value for this object.")
_CvpdnTunnelSessionDS1SlotIndex_Type = Unsigned32
_CvpdnTunnelSessionDS1SlotIndex_Object = MibTableColumn
cvpdnTunnelSessionDS1SlotIndex = _CvpdnTunnelSessionDS1SlotIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 3, 1, 1, 15),
    _CvpdnTunnelSessionDS1SlotIndex_Type()
)
cvpdnTunnelSessionDS1SlotIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelSessionDS1SlotIndex.setStatus("obsolete")
if mibBuilder.loadTexts:
    cvpdnTunnelSessionDS1SlotIndex.setDescription("The DS1 database slot index if it is associated with this user session. Only a session with a device of type asyncInternalModem will have a valid value for this object.")
_CvpdnTunnelSessionDS1PortIndex_Type = Unsigned32
_CvpdnTunnelSessionDS1PortIndex_Object = MibTableColumn
cvpdnTunnelSessionDS1PortIndex = _CvpdnTunnelSessionDS1PortIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 3, 1, 1, 16),
    _CvpdnTunnelSessionDS1PortIndex_Type()
)
cvpdnTunnelSessionDS1PortIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelSessionDS1PortIndex.setStatus("obsolete")
if mibBuilder.loadTexts:
    cvpdnTunnelSessionDS1PortIndex.setDescription("The DS1 database port index if it is associated with this user session. Only a session with a device of type asyncInternalModem will have a a valid value for this object.")
_CvpdnTunnelSessionDS1ChannelIndex_Type = Unsigned32
_CvpdnTunnelSessionDS1ChannelIndex_Object = MibTableColumn
cvpdnTunnelSessionDS1ChannelIndex = _CvpdnTunnelSessionDS1ChannelIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 3, 1, 1, 17),
    _CvpdnTunnelSessionDS1ChannelIndex_Type()
)
cvpdnTunnelSessionDS1ChannelIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelSessionDS1ChannelIndex.setStatus("obsolete")
if mibBuilder.loadTexts:
    cvpdnTunnelSessionDS1ChannelIndex.setDescription("The DS1 database channel index if it is associated with this user session. Only a session over a device of type asyncInternalModem will have a valid value for this object.")
_CvpdnTunnelSessionModemCallStartTime_Type = TimeStamp
_CvpdnTunnelSessionModemCallStartTime_Object = MibTableColumn
cvpdnTunnelSessionModemCallStartTime = _CvpdnTunnelSessionModemCallStartTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 3, 1, 1, 18),
    _CvpdnTunnelSessionModemCallStartTime_Type()
)
cvpdnTunnelSessionModemCallStartTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelSessionModemCallStartTime.setStatus("obsolete")
if mibBuilder.loadTexts:
    cvpdnTunnelSessionModemCallStartTime.setDescription("The start time of the current modem call. Only a session with a device of type asyncInternalModem will have a valid value for this object.")
_CvpdnTunnelSessionModemCallStartIndex_Type = Unsigned32
_CvpdnTunnelSessionModemCallStartIndex_Object = MibTableColumn
cvpdnTunnelSessionModemCallStartIndex = _CvpdnTunnelSessionModemCallStartIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 3, 1, 1, 19),
    _CvpdnTunnelSessionModemCallStartIndex_Type()
)
cvpdnTunnelSessionModemCallStartIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTunnelSessionModemCallStartIndex.setStatus("obsolete")
if mibBuilder.loadTexts:
    cvpdnTunnelSessionModemCallStartIndex.setDescription("Arbitrary small integer to distinguish modem calls that occurred at the same time tick. Only session over device asyncInternalModem will have a valid value for this object.")
_CvpdnSessionAttrTable_Object = MibTable
cvpdnSessionAttrTable = _CvpdnSessionAttrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 3, 2)
)
if mibBuilder.loadTexts:
    cvpdnSessionAttrTable.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionAttrTable.setDescription("Table of information about individual sessions within the active tunnels. An entry is added to the table when a new session is initiated and removed from the table when the session is terminated.")
_CvpdnSessionAttrEntry_Object = MibTableRow
cvpdnSessionAttrEntry = _CvpdnSessionAttrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 3, 2, 1)
)
cvpdnSessionAttrEntry.setIndexNames(
    (0, "CISCO-VPDN-MGMT-MIB", "cvpdnSystemTunnelType"),
    (0, "CISCO-VPDN-MGMT-MIB", "cvpdnTunnelAttrTunnelId"),
    (0, "CISCO-VPDN-MGMT-MIB", "cvpdnSessionAttrSessionId"),
)
if mibBuilder.loadTexts:
    cvpdnSessionAttrEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionAttrEntry.setDescription("An entry in the table, containing information about a single session within the tunnel.")


class _CvpdnSessionAttrSessionId_Type(Integer32):
    """Custom type cvpdnSessionAttrSessionId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CvpdnSessionAttrSessionId_Type.__name__ = "Integer32"
_CvpdnSessionAttrSessionId_Object = MibTableColumn
cvpdnSessionAttrSessionId = _CvpdnSessionAttrSessionId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 3, 2, 1, 1),
    _CvpdnSessionAttrSessionId_Type()
)
cvpdnSessionAttrSessionId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cvpdnSessionAttrSessionId.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionAttrSessionId.setDescription("The ID of an active VPDN session.")


class _CvpdnSessionAttrUserName_Type(DisplayString):
    """Custom type cvpdnSessionAttrUserName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CvpdnSessionAttrUserName_Type.__name__ = "DisplayString"
_CvpdnSessionAttrUserName_Object = MibTableColumn
cvpdnSessionAttrUserName = _CvpdnSessionAttrUserName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 3, 2, 1, 2),
    _CvpdnSessionAttrUserName_Type()
)
cvpdnSessionAttrUserName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSessionAttrUserName.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionAttrUserName.setDescription("The name of the user of the session.")


class _CvpdnSessionAttrState_Type(Integer32):
    """Custom type cvpdnSessionAttrState based on Integer32"""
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
              17,
              18)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("l2fOpening", 2),
          ("l2fOpen", 3),
          ("l2fCloseWait", 4),
          ("l2fWaitingForTunnel", 5),
          ("l2tpIdle", 6),
          ("l2tpWaitingTunnel", 7),
          ("l2tpWaitReply", 8),
          ("l2tpWaitConnect", 9),
          ("l2tpEstablished", 10),
          ("l2tpShuttingDown", 11),
          ("pptpWaitVAccess", 12),
          ("pptpPacEstablished", 13),
          ("pptpWaitTunnel", 14),
          ("pptpWaitOCRP", 15),
          ("pptpPnsEstablished", 16),
          ("pptpWaitCallDisc", 17),
          ("pptpTerminal", 18))
    )


_CvpdnSessionAttrState_Type.__name__ = "Integer32"
_CvpdnSessionAttrState_Object = MibTableColumn
cvpdnSessionAttrState = _CvpdnSessionAttrState_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 3, 2, 1, 3),
    _CvpdnSessionAttrState_Type()
)
cvpdnSessionAttrState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSessionAttrState.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionAttrState.setDescription("The current state of a tunnel session. L2F tunnel sessions will have states with the 'l2f' prefix. L2TP tunnel sessions will have states with the 'l2tp' prefix. Each state code is explained below: unknown: The current state of the tunnel's session is unknown. l2fOpening: The session has just been initiated through a tunnel and is pending for the remote end reply to complete the process. l2fOpen: The session is active. l2fCloseWait: The session has just been closed and is pending for the remote end reply to complete the process. l2fWaitingForTunnel: The session is in this state when the tunnel which this session is going through is still in CLOSED state. It waits for the tunnel to become OPEN before the session is allowed to be fully established. l2tpIdle: No session is initiated yet. l2tpWaitingTunnel: The session is waiting for the tunnel to be established. l2tpWaitReply: The session has been initiated and is pending for the remote end reply to complete the process. l2tpWaitConnect: This end has acknowledged a connection request and is waiting for the remote end to connect. l2tpEstablished: The session is active. l2tpShuttingDown: The session is in progress of shutting down. pptpWaitVAccess: The session is waiting for the creation of a virtual access interface. pptpPacEstablished: The session is active. pptpWaitTunnel: The session is waiting for the tunnel to be established. pptpWaitOCRP: The session has been initiated and is pending for the remote end reply to complete the process. pptpPnsEstablished: The session is active. pptpWaitCallDisc: Session shutdown is in progress.")
_CvpdnSessionAttrCallDuration_Type = TimeTicks
_CvpdnSessionAttrCallDuration_Object = MibTableColumn
cvpdnSessionAttrCallDuration = _CvpdnSessionAttrCallDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 3, 2, 1, 4),
    _CvpdnSessionAttrCallDuration_Type()
)
cvpdnSessionAttrCallDuration.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSessionAttrCallDuration.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionAttrCallDuration.setDescription("This object specifies the call duration of the current active session.")
_CvpdnSessionAttrPacketsOut_Type = Counter32
_CvpdnSessionAttrPacketsOut_Object = MibTableColumn
cvpdnSessionAttrPacketsOut = _CvpdnSessionAttrPacketsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 3, 2, 1, 5),
    _CvpdnSessionAttrPacketsOut_Type()
)
cvpdnSessionAttrPacketsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSessionAttrPacketsOut.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionAttrPacketsOut.setUnits("packets")
if mibBuilder.loadTexts:
    cvpdnSessionAttrPacketsOut.setDescription("The total number of output packets through this active session.")
_CvpdnSessionAttrBytesOut_Type = Counter32
_CvpdnSessionAttrBytesOut_Object = MibTableColumn
cvpdnSessionAttrBytesOut = _CvpdnSessionAttrBytesOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 3, 2, 1, 6),
    _CvpdnSessionAttrBytesOut_Type()
)
cvpdnSessionAttrBytesOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSessionAttrBytesOut.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionAttrBytesOut.setUnits("bytes")
if mibBuilder.loadTexts:
    cvpdnSessionAttrBytesOut.setDescription("The total number of output bytes through this active session.")
_CvpdnSessionAttrPacketsIn_Type = Counter32
_CvpdnSessionAttrPacketsIn_Object = MibTableColumn
cvpdnSessionAttrPacketsIn = _CvpdnSessionAttrPacketsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 3, 2, 1, 7),
    _CvpdnSessionAttrPacketsIn_Type()
)
cvpdnSessionAttrPacketsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSessionAttrPacketsIn.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionAttrPacketsIn.setUnits("packets")
if mibBuilder.loadTexts:
    cvpdnSessionAttrPacketsIn.setDescription("The total number of input packets through this active session.")
_CvpdnSessionAttrBytesIn_Type = Counter32
_CvpdnSessionAttrBytesIn_Object = MibTableColumn
cvpdnSessionAttrBytesIn = _CvpdnSessionAttrBytesIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 3, 2, 1, 8),
    _CvpdnSessionAttrBytesIn_Type()
)
cvpdnSessionAttrBytesIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSessionAttrBytesIn.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionAttrBytesIn.setUnits("bytes")
if mibBuilder.loadTexts:
    cvpdnSessionAttrBytesIn.setDescription("The total number of input bytes through this active session.")


class _CvpdnSessionAttrDeviceType_Type(Integer32):
    """Custom type cvpdnSessionAttrDeviceType based on Integer32"""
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
              8)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("asyncInternalModem", 2),
          ("async", 3),
          ("bchan", 4),
          ("sync", 5),
          ("virtualAccess", 6),
          ("xdsl", 7),
          ("cable", 8))
    )


_CvpdnSessionAttrDeviceType_Type.__name__ = "Integer32"
_CvpdnSessionAttrDeviceType_Object = MibTableColumn
cvpdnSessionAttrDeviceType = _CvpdnSessionAttrDeviceType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 3, 2, 1, 9),
    _CvpdnSessionAttrDeviceType_Type()
)
cvpdnSessionAttrDeviceType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSessionAttrDeviceType.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionAttrDeviceType.setDescription("The type of physical devices that this session is attached to for the local end of the tunnel. The meaning of each device type is explained below: other: Any device that has not been defined. asyncInternalModem: Modem Pool device of an access server. async: A regular asynchronous serial interface. sync: A regular synchronous serial interface. bchan: An ISDN call. xdsl: xDSL interface. cable: cable modem interface.")
_CvpdnSessionAttrDeviceCallerId_Type = DisplayString
_CvpdnSessionAttrDeviceCallerId_Object = MibTableColumn
cvpdnSessionAttrDeviceCallerId = _CvpdnSessionAttrDeviceCallerId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 3, 2, 1, 10),
    _CvpdnSessionAttrDeviceCallerId_Type()
)
cvpdnSessionAttrDeviceCallerId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSessionAttrDeviceCallerId.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionAttrDeviceCallerId.setDescription("The incoming caller identification of the user. It is the originating number that called into the device that initiates the session. This object can be empty since not all dial devices can provide caller ID information.")
_CvpdnSessionAttrDevicePhyId_Type = InterfaceIndexOrZero
_CvpdnSessionAttrDevicePhyId_Object = MibTableColumn
cvpdnSessionAttrDevicePhyId = _CvpdnSessionAttrDevicePhyId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 3, 2, 1, 11),
    _CvpdnSessionAttrDevicePhyId_Type()
)
cvpdnSessionAttrDevicePhyId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSessionAttrDevicePhyId.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionAttrDevicePhyId.setDescription("The device ID of the physical interface for the session. The object is the the interface index which points to the ifTable. For virtual interfaces that are not in the ifTable, the value will be zero.")
_CvpdnSessionAttrMultilink_Type = TruthValue
_CvpdnSessionAttrMultilink_Object = MibTableColumn
cvpdnSessionAttrMultilink = _CvpdnSessionAttrMultilink_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 3, 2, 1, 12),
    _CvpdnSessionAttrMultilink_Type()
)
cvpdnSessionAttrMultilink.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSessionAttrMultilink.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionAttrMultilink.setDescription("This object indicates whether the session is part of a multilink PPP bundle, even if there is only one link or session in the bundle. If it is multilink PPP, the value is true.")
_CvpdnSessionAttrModemSlotIndex_Type = Unsigned32
_CvpdnSessionAttrModemSlotIndex_Object = MibTableColumn
cvpdnSessionAttrModemSlotIndex = _CvpdnSessionAttrModemSlotIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 3, 2, 1, 13),
    _CvpdnSessionAttrModemSlotIndex_Type()
)
cvpdnSessionAttrModemSlotIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSessionAttrModemSlotIndex.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionAttrModemSlotIndex.setDescription("The Modem Pool database slot index if it is associated with this session. Only a session with device of type 'asyncInternalModem' will have a valid value for this object; otherwise, it is not instantiated.")
_CvpdnSessionAttrModemPortIndex_Type = Unsigned32
_CvpdnSessionAttrModemPortIndex_Object = MibTableColumn
cvpdnSessionAttrModemPortIndex = _CvpdnSessionAttrModemPortIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 3, 2, 1, 14),
    _CvpdnSessionAttrModemPortIndex_Type()
)
cvpdnSessionAttrModemPortIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSessionAttrModemPortIndex.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionAttrModemPortIndex.setDescription("The Modem Pool database port index if it is associated with this session. Only a session with a device of type 'asyncInternalModem' will have a valid value for this object; otherwise, it is not instantiated.")
_CvpdnSessionAttrDS1SlotIndex_Type = Unsigned32
_CvpdnSessionAttrDS1SlotIndex_Object = MibTableColumn
cvpdnSessionAttrDS1SlotIndex = _CvpdnSessionAttrDS1SlotIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 3, 2, 1, 15),
    _CvpdnSessionAttrDS1SlotIndex_Type()
)
cvpdnSessionAttrDS1SlotIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSessionAttrDS1SlotIndex.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionAttrDS1SlotIndex.setDescription("The DS1 database slot index if it is associated with this session. Only a session with a device of type 'asyncInternalModem' will have a valid value for this object; otherwise it is not instantiated.")
_CvpdnSessionAttrDS1PortIndex_Type = Unsigned32
_CvpdnSessionAttrDS1PortIndex_Object = MibTableColumn
cvpdnSessionAttrDS1PortIndex = _CvpdnSessionAttrDS1PortIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 3, 2, 1, 16),
    _CvpdnSessionAttrDS1PortIndex_Type()
)
cvpdnSessionAttrDS1PortIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSessionAttrDS1PortIndex.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionAttrDS1PortIndex.setDescription("The DS1 database port index if it is associated with this session. Only a session with a device of type 'asyncInternalModem' will have a valid value for this object; otherwise it is not instantiated.")
_CvpdnSessionAttrDS1ChannelIndex_Type = Unsigned32
_CvpdnSessionAttrDS1ChannelIndex_Object = MibTableColumn
cvpdnSessionAttrDS1ChannelIndex = _CvpdnSessionAttrDS1ChannelIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 3, 2, 1, 17),
    _CvpdnSessionAttrDS1ChannelIndex_Type()
)
cvpdnSessionAttrDS1ChannelIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSessionAttrDS1ChannelIndex.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionAttrDS1ChannelIndex.setDescription("The DS1 database channel index if it is associated with this session. Only a session over a device of type 'asyncInternalModem' will have a valid value for this object; otherwise it is not instantiated.")
_CvpdnSessionAttrModemCallStartTime_Type = TimeStamp
_CvpdnSessionAttrModemCallStartTime_Object = MibTableColumn
cvpdnSessionAttrModemCallStartTime = _CvpdnSessionAttrModemCallStartTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 3, 2, 1, 18),
    _CvpdnSessionAttrModemCallStartTime_Type()
)
cvpdnSessionAttrModemCallStartTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSessionAttrModemCallStartTime.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionAttrModemCallStartTime.setDescription("The start time of the current modem call. Only a session with a device of type 'asyncInternalModem' will have a valid value for this object; otherwise, it is not instantiated.")
_CvpdnSessionAttrModemCallStartIndex_Type = Unsigned32
_CvpdnSessionAttrModemCallStartIndex_Object = MibTableColumn
cvpdnSessionAttrModemCallStartIndex = _CvpdnSessionAttrModemCallStartIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 3, 2, 1, 19),
    _CvpdnSessionAttrModemCallStartIndex_Type()
)
cvpdnSessionAttrModemCallStartIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSessionAttrModemCallStartIndex.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionAttrModemCallStartIndex.setDescription("Arbitrary small integer to distinguish modem calls that occurred at the same time tick. Only session over device 'asyncInternalModem' will have a valid value for this object; otherwise, it is not instantiated.")
_CvpdnSessionAttrVirtualCircuitID_Type = Unsigned32
_CvpdnSessionAttrVirtualCircuitID_Object = MibTableColumn
cvpdnSessionAttrVirtualCircuitID = _CvpdnSessionAttrVirtualCircuitID_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 3, 2, 1, 20),
    _CvpdnSessionAttrVirtualCircuitID_Type()
)
cvpdnSessionAttrVirtualCircuitID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSessionAttrVirtualCircuitID.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionAttrVirtualCircuitID.setDescription("The virtual circuit ID of an active Layer 2 VPN session.")
_CvpdnSessionAttrSentPktsDropped_Type = Counter32
_CvpdnSessionAttrSentPktsDropped_Object = MibTableColumn
cvpdnSessionAttrSentPktsDropped = _CvpdnSessionAttrSentPktsDropped_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 3, 2, 1, 21),
    _CvpdnSessionAttrSentPktsDropped_Type()
)
cvpdnSessionAttrSentPktsDropped.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSessionAttrSentPktsDropped.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionAttrSentPktsDropped.setUnits("packets")
if mibBuilder.loadTexts:
    cvpdnSessionAttrSentPktsDropped.setDescription("The total number of dropped packets that could not be sent into this active session.")
_CvpdnSessionAttrRecvPktsDropped_Type = Counter32
_CvpdnSessionAttrRecvPktsDropped_Object = MibTableColumn
cvpdnSessionAttrRecvPktsDropped = _CvpdnSessionAttrRecvPktsDropped_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 3, 2, 1, 22),
    _CvpdnSessionAttrRecvPktsDropped_Type()
)
cvpdnSessionAttrRecvPktsDropped.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSessionAttrRecvPktsDropped.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionAttrRecvPktsDropped.setUnits("packets")
if mibBuilder.loadTexts:
    cvpdnSessionAttrRecvPktsDropped.setDescription("The total number of dropped packets that were received from this active session.")


class _CvpdnSessionAttrMultilinkBundle_Type(SnmpAdminString):
    """Custom type cvpdnSessionAttrMultilinkBundle based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CvpdnSessionAttrMultilinkBundle_Type.__name__ = "SnmpAdminString"
_CvpdnSessionAttrMultilinkBundle_Object = MibTableColumn
cvpdnSessionAttrMultilinkBundle = _CvpdnSessionAttrMultilinkBundle_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 3, 2, 1, 23),
    _CvpdnSessionAttrMultilinkBundle_Type()
)
cvpdnSessionAttrMultilinkBundle.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSessionAttrMultilinkBundle.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionAttrMultilinkBundle.setDescription("This object specifies the name of the multilink bundle to which this session belongs. The value of this object is only valid when the value of cvpdnSessionAttrMultilink is 'true'. If the value of cvpdnSessionAttrMultilink is 'false', then the value of this object will be the empty string.")
_CvpdnSessionAttrMultilinkIfIndex_Type = InterfaceIndexOrZero
_CvpdnSessionAttrMultilinkIfIndex_Object = MibTableColumn
cvpdnSessionAttrMultilinkIfIndex = _CvpdnSessionAttrMultilinkIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 3, 2, 1, 24),
    _CvpdnSessionAttrMultilinkIfIndex_Type()
)
cvpdnSessionAttrMultilinkIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnSessionAttrMultilinkIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionAttrMultilinkIfIndex.setDescription("This object specifies the ifIndex of the multilink bundle to which this session belongs. The value of this object is only valid when the value of cvpdnSessionAttrMultilink is 'true'. If the value of cvpdnSessionAttrMultilink is 'false', then the value of this object will be zero.")
_CvpdnUserToFailHistInfo_ObjectIdentity = ObjectIdentity
cvpdnUserToFailHistInfo = _CvpdnUserToFailHistInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 4)
)
_CvpdnUserToFailHistInfoTable_Object = MibTable
cvpdnUserToFailHistInfoTable = _CvpdnUserToFailHistInfoTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cvpdnUserToFailHistInfoTable.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnUserToFailHistInfoTable.setDescription("Table of the record of failure objects which can be referenced by an user name. Only a name that has a valid item in the Cisco IOS VPDN failure history table will yield a valid entry in this table. The table has a maximum size of 50 entries. Only the newest 50 entries will be kept in the table.")
_CvpdnUserToFailHistInfoEntry_Object = MibTableRow
cvpdnUserToFailHistInfoEntry = _CvpdnUserToFailHistInfoEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 4, 1, 1)
)
cvpdnUserToFailHistInfoEntry.setIndexNames(
    (0, "CISCO-VPDN-MGMT-MIB", "cvpdnUnameToFailHistUname"),
    (0, "CISCO-VPDN-MGMT-MIB", "cvpdnUnameToFailHistTunnelId"),
)
if mibBuilder.loadTexts:
    cvpdnUserToFailHistInfoEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnUserToFailHistInfoEntry.setDescription("An entry in the table, containing failure history relevant to an user name.")


class _CvpdnUnameToFailHistUname_Type(DisplayString):
    """Custom type cvpdnUnameToFailHistUname based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CvpdnUnameToFailHistUname_Type.__name__ = "DisplayString"
_CvpdnUnameToFailHistUname_Object = MibTableColumn
cvpdnUnameToFailHistUname = _CvpdnUnameToFailHistUname_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 4, 1, 1, 1),
    _CvpdnUnameToFailHistUname_Type()
)
cvpdnUnameToFailHistUname.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cvpdnUnameToFailHistUname.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnUnameToFailHistUname.setDescription("The user name for this failure entry.")
_CvpdnUnameToFailHistTunnelId_Type = Unsigned32
_CvpdnUnameToFailHistTunnelId_Object = MibTableColumn
cvpdnUnameToFailHistTunnelId = _CvpdnUnameToFailHistTunnelId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 4, 1, 1, 2),
    _CvpdnUnameToFailHistTunnelId_Type()
)
cvpdnUnameToFailHistTunnelId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cvpdnUnameToFailHistTunnelId.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnUnameToFailHistTunnelId.setDescription("The Tunnel ID for this failure entry. If it is the instigator of the tunnel, the ID is the TS tunnel ID, otherwise it is the NAS tunnel ID.")
_CvpdnUnameToFailHistUserId_Type = Unsigned32
_CvpdnUnameToFailHistUserId_Object = MibTableColumn
cvpdnUnameToFailHistUserId = _CvpdnUnameToFailHistUserId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 4, 1, 1, 3),
    _CvpdnUnameToFailHistUserId_Type()
)
cvpdnUnameToFailHistUserId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnUnameToFailHistUserId.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnUnameToFailHistUserId.setDescription("The user ID of this failure entry.")
_CvpdnUnameToFailHistLocalInitConn_Type = TruthValue
_CvpdnUnameToFailHistLocalInitConn_Object = MibTableColumn
cvpdnUnameToFailHistLocalInitConn = _CvpdnUnameToFailHistLocalInitConn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 4, 1, 1, 4),
    _CvpdnUnameToFailHistLocalInitConn_Type()
)
cvpdnUnameToFailHistLocalInitConn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnUnameToFailHistLocalInitConn.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnUnameToFailHistLocalInitConn.setDescription("This object indicates whether the tunnel in which the failure occurred was generated locally or not.")
_CvpdnUnameToFailHistLocalName_Type = DisplayString
_CvpdnUnameToFailHistLocalName_Object = MibTableColumn
cvpdnUnameToFailHistLocalName = _CvpdnUnameToFailHistLocalName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 4, 1, 1, 5),
    _CvpdnUnameToFailHistLocalName_Type()
)
cvpdnUnameToFailHistLocalName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnUnameToFailHistLocalName.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnUnameToFailHistLocalName.setDescription("The local name of the VPDN tunnel in which the failure occurred. It will be the NAS name of the tunnel if the system serves as the NAS, or the TS name of the tunnel if the system serves as the tunnel server. The local name is the configured host name of the system. This object can be empty if the failure occurred prior to successful tunnel projection, thus no source name will be available.")
_CvpdnUnameToFailHistRemoteName_Type = DisplayString
_CvpdnUnameToFailHistRemoteName_Object = MibTableColumn
cvpdnUnameToFailHistRemoteName = _CvpdnUnameToFailHistRemoteName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 4, 1, 1, 6),
    _CvpdnUnameToFailHistRemoteName_Type()
)
cvpdnUnameToFailHistRemoteName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnUnameToFailHistRemoteName.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnUnameToFailHistRemoteName.setDescription("The remote name of the VPDN tunnel in which the failure occurred. It will be the tunnel server name of the tunnel if the system is a NAS, or the NAS name of the tunnel if the system serves as the tunnel server. This object can be empty if the failure occurred prior to successful tunnel projection, thus no source name will be available.")
_CvpdnUnameToFailHistSourceIp_Type = IpAddress
_CvpdnUnameToFailHistSourceIp_Object = MibTableColumn
cvpdnUnameToFailHistSourceIp = _CvpdnUnameToFailHistSourceIp_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 4, 1, 1, 7),
    _CvpdnUnameToFailHistSourceIp_Type()
)
cvpdnUnameToFailHistSourceIp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnUnameToFailHistSourceIp.setStatus("deprecated")
if mibBuilder.loadTexts:
    cvpdnUnameToFailHistSourceIp.setDescription("The source IP address of the tunnel in which the failure occurred. This IP address is that of the interface at the instigator end of the tunnel.")
_CvpdnUnameToFailHistDestIp_Type = IpAddress
_CvpdnUnameToFailHistDestIp_Object = MibTableColumn
cvpdnUnameToFailHistDestIp = _CvpdnUnameToFailHistDestIp_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 4, 1, 1, 8),
    _CvpdnUnameToFailHistDestIp_Type()
)
cvpdnUnameToFailHistDestIp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnUnameToFailHistDestIp.setStatus("deprecated")
if mibBuilder.loadTexts:
    cvpdnUnameToFailHistDestIp.setDescription("The destination IP address of the tunnel in which the failure occurred. This IP address is that of the interface at the receiver end of the tunnel.")
_CvpdnUnameToFailHistCount_Type = Counter32
_CvpdnUnameToFailHistCount_Object = MibTableColumn
cvpdnUnameToFailHistCount = _CvpdnUnameToFailHistCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 4, 1, 1, 9),
    _CvpdnUnameToFailHistCount_Type()
)
cvpdnUnameToFailHistCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnUnameToFailHistCount.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnUnameToFailHistCount.setUnits("failures")
if mibBuilder.loadTexts:
    cvpdnUnameToFailHistCount.setDescription("This object is incremented when multiple failures has been experienced by this user on this tunnel. Seeing a delta of >1 is an indication that the current failure record is the latest of a series of failures that has been recorded.")
_CvpdnUnameToFailHistFailTime_Type = TimeStamp
_CvpdnUnameToFailHistFailTime_Object = MibTableColumn
cvpdnUnameToFailHistFailTime = _CvpdnUnameToFailHistFailTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 4, 1, 1, 10),
    _CvpdnUnameToFailHistFailTime_Type()
)
cvpdnUnameToFailHistFailTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnUnameToFailHistFailTime.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnUnameToFailHistFailTime.setDescription("This object specifies the time when the failure is occurred.")


class _CvpdnUnameToFailHistFailType_Type(DisplayString):
    """Custom type cvpdnUnameToFailHistFailType based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CvpdnUnameToFailHistFailType_Type.__name__ = "DisplayString"
_CvpdnUnameToFailHistFailType_Object = MibTableColumn
cvpdnUnameToFailHistFailType = _CvpdnUnameToFailHistFailType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 4, 1, 1, 11),
    _CvpdnUnameToFailHistFailType_Type()
)
cvpdnUnameToFailHistFailType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnUnameToFailHistFailType.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnUnameToFailHistFailType.setDescription("The type of failure for the current failure record. It comes in a form of a an ASCII string which describes the type of failure.")


class _CvpdnUnameToFailHistFailReason_Type(DisplayString):
    """Custom type cvpdnUnameToFailHistFailReason based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CvpdnUnameToFailHistFailReason_Type.__name__ = "DisplayString"
_CvpdnUnameToFailHistFailReason_Object = MibTableColumn
cvpdnUnameToFailHistFailReason = _CvpdnUnameToFailHistFailReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 4, 1, 1, 12),
    _CvpdnUnameToFailHistFailReason_Type()
)
cvpdnUnameToFailHistFailReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnUnameToFailHistFailReason.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnUnameToFailHistFailReason.setDescription("The reason of failure for the current failure record.")
_CvpdnUnameToFailHistSourceInetType_Type = InetAddressType
_CvpdnUnameToFailHistSourceInetType_Object = MibTableColumn
cvpdnUnameToFailHistSourceInetType = _CvpdnUnameToFailHistSourceInetType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 4, 1, 1, 13),
    _CvpdnUnameToFailHistSourceInetType_Type()
)
cvpdnUnameToFailHistSourceInetType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnUnameToFailHistSourceInetType.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnUnameToFailHistSourceInetType.setDescription("Indicates the type of address contained in cvpdnUnameToFailHistSourceInetAddr.")
_CvpdnUnameToFailHistSourceInetAddr_Type = InetAddress
_CvpdnUnameToFailHistSourceInetAddr_Object = MibTableColumn
cvpdnUnameToFailHistSourceInetAddr = _CvpdnUnameToFailHistSourceInetAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 4, 1, 1, 14),
    _CvpdnUnameToFailHistSourceInetAddr_Type()
)
cvpdnUnameToFailHistSourceInetAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnUnameToFailHistSourceInetAddr.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnUnameToFailHistSourceInetAddr.setDescription("The source IP address of the tunnel in which the failure occurred. This IP address is that of the interface at the instigator end of the tunnel. The instigator end is the peer which initiates the tunnel estalishment. The type of this address is determined by the value of cvpdnUnameToFailHistSourceInetType.")
_CvpdnUnameToFailHistDestInetType_Type = InetAddressType
_CvpdnUnameToFailHistDestInetType_Object = MibTableColumn
cvpdnUnameToFailHistDestInetType = _CvpdnUnameToFailHistDestInetType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 4, 1, 1, 15),
    _CvpdnUnameToFailHistDestInetType_Type()
)
cvpdnUnameToFailHistDestInetType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnUnameToFailHistDestInetType.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnUnameToFailHistDestInetType.setDescription("Indicates the type of address contained in cvpdnUnameToFailHistDestInetAddr.")
_CvpdnUnameToFailHistDestInetAddr_Type = InetAddress
_CvpdnUnameToFailHistDestInetAddr_Object = MibTableColumn
cvpdnUnameToFailHistDestInetAddr = _CvpdnUnameToFailHistDestInetAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 4, 1, 1, 16),
    _CvpdnUnameToFailHistDestInetAddr_Type()
)
cvpdnUnameToFailHistDestInetAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnUnameToFailHistDestInetAddr.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnUnameToFailHistDestInetAddr.setDescription("The destination IP address of the tunnel in which the failure occurred. This IP address is that of the interface at the receiver end of the tunnel. The type of this address is determined by the value of cvpdnUnameToFailHistDestInetType.")
_CvpdnTemplateInfo_ObjectIdentity = ObjectIdentity
cvpdnTemplateInfo = _CvpdnTemplateInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 5)
)
_CvpdnTemplateTable_Object = MibTable
cvpdnTemplateTable = _CvpdnTemplateTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 5, 1)
)
if mibBuilder.loadTexts:
    cvpdnTemplateTable.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnTemplateTable.setDescription("Table of information about the VPDN templates. The VPDN template is a grouping mechanism that allows configuration settings to be shared among multiple VPDN groups. One such setting is a limit on the number of active sessions across all VPDN groups associated with the template. The template table allows customers to monitor template-wide information such as tracking the allocation of sessions across templates.")
_CvpdnTemplateEntry_Object = MibTableRow
cvpdnTemplateEntry = _CvpdnTemplateEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 5, 1, 1)
)
cvpdnTemplateEntry.setIndexNames(
    (1, "CISCO-VPDN-MGMT-MIB", "cvpdnTemplateName"),
)
if mibBuilder.loadTexts:
    cvpdnTemplateEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnTemplateEntry.setDescription("An entry in the table, containing information about a single VPDN template.")


class _CvpdnTemplateName_Type(SnmpAdminString):
    """Custom type cvpdnTemplateName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CvpdnTemplateName_Type.__name__ = "SnmpAdminString"
_CvpdnTemplateName_Object = MibTableColumn
cvpdnTemplateName = _CvpdnTemplateName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 5, 1, 1, 1),
    _CvpdnTemplateName_Type()
)
cvpdnTemplateName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cvpdnTemplateName.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnTemplateName.setDescription("The name of the VPDN template.")
_CvpdnTemplateActiveSessions_Type = Gauge32
_CvpdnTemplateActiveSessions_Object = MibTableColumn
cvpdnTemplateActiveSessions = _CvpdnTemplateActiveSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 5, 1, 1, 2),
    _CvpdnTemplateActiveSessions_Type()
)
cvpdnTemplateActiveSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnTemplateActiveSessions.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnTemplateActiveSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    cvpdnTemplateActiveSessions.setDescription("The total number of active session in all groups associated with the template.")
_CvpdnMultilinkInfo_ObjectIdentity = ObjectIdentity
cvpdnMultilinkInfo = _CvpdnMultilinkInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 6)
)
_CvpdnBundlesWithOneLink_Type = Gauge32
_CvpdnBundlesWithOneLink_Object = MibScalar
cvpdnBundlesWithOneLink = _CvpdnBundlesWithOneLink_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 6, 1),
    _CvpdnBundlesWithOneLink_Type()
)
cvpdnBundlesWithOneLink.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnBundlesWithOneLink.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnBundlesWithOneLink.setDescription("The total number of bundles comprised of a single link.")
_CvpdnBundlesWithTwoLinks_Type = Gauge32
_CvpdnBundlesWithTwoLinks_Object = MibScalar
cvpdnBundlesWithTwoLinks = _CvpdnBundlesWithTwoLinks_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 6, 2),
    _CvpdnBundlesWithTwoLinks_Type()
)
cvpdnBundlesWithTwoLinks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnBundlesWithTwoLinks.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnBundlesWithTwoLinks.setDescription("The total number of bundles comprised of two links.")
_CvpdnBundlesWithMoreThanTwoLinks_Type = Gauge32
_CvpdnBundlesWithMoreThanTwoLinks_Object = MibScalar
cvpdnBundlesWithMoreThanTwoLinks = _CvpdnBundlesWithMoreThanTwoLinks_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 6, 3),
    _CvpdnBundlesWithMoreThanTwoLinks_Type()
)
cvpdnBundlesWithMoreThanTwoLinks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnBundlesWithMoreThanTwoLinks.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnBundlesWithMoreThanTwoLinks.setDescription("The total number of bundles comprised of more than two links.")
_CvpdnBundleTable_Object = MibTable
cvpdnBundleTable = _CvpdnBundleTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 6, 4)
)
if mibBuilder.loadTexts:
    cvpdnBundleTable.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnBundleTable.setDescription("Table that describes the multilink PPP attributes of the active VPDN sessions.")
_CvpdnBundleEntry_Object = MibTableRow
cvpdnBundleEntry = _CvpdnBundleEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 6, 4, 1)
)
cvpdnBundleEntry.setIndexNames(
    (0, "CISCO-VPDN-MGMT-MIB", "cvpdnBundleName"),
)
if mibBuilder.loadTexts:
    cvpdnBundleEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnBundleEntry.setDescription("An entry in this table represents an active multilink PPP bundle that belongs to a VPDN tunnel.")


class _CvpdnBundleName_Type(SnmpAdminString):
    """Custom type cvpdnBundleName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CvpdnBundleName_Type.__name__ = "SnmpAdminString"
_CvpdnBundleName_Object = MibTableColumn
cvpdnBundleName = _CvpdnBundleName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 6, 4, 1, 1),
    _CvpdnBundleName_Type()
)
cvpdnBundleName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cvpdnBundleName.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnBundleName.setDescription("The name of the multilink PPP bundle associated with a VPDN tunnel.")
_CvpdnBundleLinkCount_Type = Gauge32
_CvpdnBundleLinkCount_Object = MibTableColumn
cvpdnBundleLinkCount = _CvpdnBundleLinkCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 6, 4, 1, 2),
    _CvpdnBundleLinkCount_Type()
)
cvpdnBundleLinkCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnBundleLinkCount.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnBundleLinkCount.setUnits("links")
if mibBuilder.loadTexts:
    cvpdnBundleLinkCount.setDescription("The total number of active links in a multilink PPP bundle associated with a VPDN tunnel.")


class _CvpdnBundleEndpointType_Type(Integer32):
    """Custom type cvpdnBundleEndpointType based on Integer32"""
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
              8)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("hostname", 2),
          ("string", 3),
          ("macAddress", 4),
          ("ipV4Address", 5),
          ("ipV6Address", 6),
          ("phone", 7),
          ("magicNumber", 8))
    )


_CvpdnBundleEndpointType_Type.__name__ = "Integer32"
_CvpdnBundleEndpointType_Object = MibTableColumn
cvpdnBundleEndpointType = _CvpdnBundleEndpointType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 6, 4, 1, 3),
    _CvpdnBundleEndpointType_Type()
)
cvpdnBundleEndpointType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnBundleEndpointType.setStatus("deprecated")
if mibBuilder.loadTexts:
    cvpdnBundleEndpointType.setDescription("The multilink PPP bundle discriminator type associated with a VPDN tunnel. The value of this object represents the type of discriminator used in cvpdnBundleEndpoint. none: No endpoint discriminator was supplied, the default value is being used. hostname: The router's hostname is being used as discriminator. string: User specified string is being used as discriminator. macAddress: A MAC address as defined by the MacAddress textual convention is being used as discriminator. ipV4Address: An IP address as defined by the InetAddressIPv4 textual convention is being used as discriminator. ipV6Address: An IP address as defined by the InetAddressIPv6 textual convention is being used as discriminator. phone: The PSTN phone number is being used as discriminator. magicNumber: A magic number is being used as discriminator.")


class _CvpdnBundleEndpoint_Type(OctetString):
    """Custom type cvpdnBundleEndpoint based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CvpdnBundleEndpoint_Type.__name__ = "OctetString"
_CvpdnBundleEndpoint_Object = MibTableColumn
cvpdnBundleEndpoint = _CvpdnBundleEndpoint_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 6, 4, 1, 4),
    _CvpdnBundleEndpoint_Type()
)
cvpdnBundleEndpoint.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnBundleEndpoint.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnBundleEndpoint.setDescription("Indicates the discriminator used in this bundle that is associated with a VPDN tunnel.")
_CvpdnBundlePeerIpAddrType_Type = InetAddressType
_CvpdnBundlePeerIpAddrType_Object = MibTableColumn
cvpdnBundlePeerIpAddrType = _CvpdnBundlePeerIpAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 6, 4, 1, 5),
    _CvpdnBundlePeerIpAddrType_Type()
)
cvpdnBundlePeerIpAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnBundlePeerIpAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnBundlePeerIpAddrType.setDescription("Indicates the type of address contained in cvpdnBundlePeerIpAddr.")
_CvpdnBundlePeerIpAddr_Type = InetAddress
_CvpdnBundlePeerIpAddr_Object = MibTableColumn
cvpdnBundlePeerIpAddr = _CvpdnBundlePeerIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 6, 4, 1, 6),
    _CvpdnBundlePeerIpAddr_Type()
)
cvpdnBundlePeerIpAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnBundlePeerIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnBundlePeerIpAddr.setDescription("The IP address of the multilink PPP peer in a VPDN tunnel.")
_CvpdnBundleEndpointClass_Type = EndpointClass
_CvpdnBundleEndpointClass_Object = MibTableColumn
cvpdnBundleEndpointClass = _CvpdnBundleEndpointClass_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 6, 4, 1, 7),
    _CvpdnBundleEndpointClass_Type()
)
cvpdnBundleEndpointClass.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnBundleEndpointClass.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnBundleEndpointClass.setDescription("The multilink PPP bundle discriminator class associated with a VPDN tunnel. The value of this object represents the type of discriminator used in cvpdnBundleEndpoint.")
_CvpdnBundleLastChanged_Type = TimeStamp
_CvpdnBundleLastChanged_Object = MibScalar
cvpdnBundleLastChanged = _CvpdnBundleLastChanged_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 6, 5),
    _CvpdnBundleLastChanged_Type()
)
cvpdnBundleLastChanged.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnBundleLastChanged.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnBundleLastChanged.setDescription("The value of the sysUpTime object when the contents of cvpdnBundleTable last changed.")
_CvpdnBundleChildTable_Object = MibTable
cvpdnBundleChildTable = _CvpdnBundleChildTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 6, 6)
)
if mibBuilder.loadTexts:
    cvpdnBundleChildTable.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnBundleChildTable.setDescription("A table that exposes the containment relationship between a multilink PPP bundle and a VPDN tunnel.")
_CvpdnBundleChildEntry_Object = MibTableRow
cvpdnBundleChildEntry = _CvpdnBundleChildEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 6, 6, 1)
)
cvpdnBundleChildEntry.setIndexNames(
    (0, "CISCO-VPDN-MGMT-MIB", "cvpdnBundleName"),
    (0, "CISCO-VPDN-MGMT-MIB", "cvpdnBundleChildTunnelType"),
    (0, "CISCO-VPDN-MGMT-MIB", "cvpdnBundleChildTunnelId"),
    (0, "CISCO-VPDN-MGMT-MIB", "cvpdnBundleChildSessionId"),
)
if mibBuilder.loadTexts:
    cvpdnBundleChildEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnBundleChildEntry.setDescription("An entry in this table represents a session that belongs to a VPDN tunnel and to a multilink PPP bundle.")
_CvpdnBundleChildTunnelType_Type = TunnelType
_CvpdnBundleChildTunnelType_Object = MibTableColumn
cvpdnBundleChildTunnelType = _CvpdnBundleChildTunnelType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 6, 6, 1, 1),
    _CvpdnBundleChildTunnelType_Type()
)
cvpdnBundleChildTunnelType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cvpdnBundleChildTunnelType.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnBundleChildTunnelType.setDescription("The tunnel type. This is the tunnel protocol of an active VPDN session that is associated with a multilink PPP bundle.")
_CvpdnBundleChildTunnelId_Type = Unsigned32
_CvpdnBundleChildTunnelId_Object = MibTableColumn
cvpdnBundleChildTunnelId = _CvpdnBundleChildTunnelId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 6, 6, 1, 2),
    _CvpdnBundleChildTunnelId_Type()
)
cvpdnBundleChildTunnelId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cvpdnBundleChildTunnelId.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnBundleChildTunnelId.setDescription("The Tunnel ID of an active VPDN session that is associated with a multilink PPP bundle.")
_CvpdnBundleChildSessionId_Type = Unsigned32
_CvpdnBundleChildSessionId_Object = MibTableColumn
cvpdnBundleChildSessionId = _CvpdnBundleChildSessionId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 1, 6, 6, 1, 3),
    _CvpdnBundleChildSessionId_Type()
)
cvpdnBundleChildSessionId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvpdnBundleChildSessionId.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnBundleChildSessionId.setDescription("The ID of an active VPDN session that is associated with a multilink PPP bundle.")
_CiscoVpdnMgmtMIBConformance_ObjectIdentity = ObjectIdentity
ciscoVpdnMgmtMIBConformance = _CiscoVpdnMgmtMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 3)
)
_CiscoVpdnMgmtMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoVpdnMgmtMIBCompliances = _CiscoVpdnMgmtMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 3, 1)
)
_CiscoVpdnMgmtMIBGroups_ObjectIdentity = ObjectIdentity
ciscoVpdnMgmtMIBGroups = _CiscoVpdnMgmtMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 3, 2)
)

# Managed Objects groups

cvpdnSystemInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 3, 2, 1)
)
cvpdnSystemInfoGroup.setObjects(
      *(("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelTotal"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSessionTotal"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnDeniedUsersTotal"))
)
if mibBuilder.loadTexts:
    cvpdnSystemInfoGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    cvpdnSystemInfoGroup.setDescription("A collection of objects providing VPDN system status information.")

cvpdnTunnelInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 3, 2, 2)
)
cvpdnTunnelInfoGroup.setObjects(
      *(("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelRemoteTunnelId"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelLocalName"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelRemoteName"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelRemoteEndpointName"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelLocalInitConnection"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelOrigCause"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelState"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelActiveSessions"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelDeniedUsers"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelSoftshut"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelNetworkServiceType"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelLocalIpAddress"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelSourceIpAddress"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelRemoteIpAddress"))
)
if mibBuilder.loadTexts:
    cvpdnTunnelInfoGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    cvpdnTunnelInfoGroup.setDescription("A collection of objects providing VPDN tunnel status information.")

cvpdnTunnelSessionInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 3, 2, 3)
)
cvpdnTunnelSessionInfoGroup.setObjects(
      *(("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelSessionUserName"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelSessionState"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelSessionCallDuration"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelSessionPacketsOut"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelSessionBytesOut"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelSessionPacketsIn"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelSessionBytesIn"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelSessionDeviceType"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelSessionDeviceCallerId"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelSessionDevicePhyId"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelSessionMultilink"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelSessionModemSlotIndex"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelSessionModemPortIndex"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelSessionDS1SlotIndex"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelSessionDS1PortIndex"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelSessionDS1ChannelIndex"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelSessionModemCallStartTime"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelSessionModemCallStartIndex"))
)
if mibBuilder.loadTexts:
    cvpdnTunnelSessionInfoGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    cvpdnTunnelSessionInfoGroup.setDescription("A collection of objects providing session information of VPDN tunnel.")

cvpdnUserToFailHistInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 3, 2, 4)
)
cvpdnUserToFailHistInfoGroup.setObjects(
      *(("CISCO-VPDN-MGMT-MIB", "cvpdnUnameToFailHistUserId"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnUnameToFailHistLocalInitConn"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnUnameToFailHistLocalName"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnUnameToFailHistRemoteName"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnUnameToFailHistSourceIp"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnUnameToFailHistDestIp"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnUnameToFailHistCount"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnUnameToFailHistFailTime"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnUnameToFailHistFailType"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnUnameToFailHistFailReason"))
)
if mibBuilder.loadTexts:
    cvpdnUserToFailHistInfoGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cvpdnUserToFailHistInfoGroup.setDescription("A collection of objects providing user failure information of VPDN system.")

cvpdnSystemGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 3, 2, 5)
)
cvpdnSystemGroup.setObjects(
      *(("CISCO-VPDN-MGMT-MIB", "cvpdnSystemTunnelTotal"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSystemSessionTotal"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSystemDeniedUsersTotal"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSystemInitialConnReq"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSystemSuccessConnReq"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSystemFailedConnReq"))
)
if mibBuilder.loadTexts:
    cvpdnSystemGroup.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSystemGroup.setDescription("A collection of objects providing VPDN system status information for multiple tunnel types.")

cvpdnTunnelAttrGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 3, 2, 6)
)
cvpdnTunnelAttrGroup.setObjects(
      *(("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelAttrRemoteTunnelId"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelAttrLocalName"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelAttrRemoteName"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelAttrRemoteEndpointName"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelAttrLocalInitConnection"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelAttrOrigCause"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelAttrState"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelAttrActiveSessions"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelAttrDeniedUsers"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelAttrSoftshut"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelAttrNetworkServiceType"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelAttrLocalIpAddress"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelAttrSourceIpAddress"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelAttrRemoteIpAddress"))
)
if mibBuilder.loadTexts:
    cvpdnTunnelAttrGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cvpdnTunnelAttrGroup.setDescription("A collection of objects providing VPDN tunnel attribute information for multiple tunnel types.")

cvpdnSessionAttrGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 3, 2, 7)
)
cvpdnSessionAttrGroup.setObjects(
      *(("CISCO-VPDN-MGMT-MIB", "cvpdnSessionAttrUserName"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSessionAttrState"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSessionAttrCallDuration"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSessionAttrPacketsOut"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSessionAttrBytesOut"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSessionAttrPacketsIn"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSessionAttrBytesIn"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSessionAttrDeviceType"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSessionAttrDeviceCallerId"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSessionAttrDevicePhyId"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSessionAttrMultilink"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSessionAttrModemSlotIndex"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSessionAttrModemPortIndex"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSessionAttrDS1SlotIndex"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSessionAttrDS1PortIndex"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSessionAttrDS1ChannelIndex"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSessionAttrModemCallStartTime"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSessionAttrModemCallStartIndex"))
)
if mibBuilder.loadTexts:
    cvpdnSessionAttrGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cvpdnSessionAttrGroup.setDescription("A collection of objects providing session attributed information for multiple tunnel types.")

cvpdnSessionAttrGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 3, 2, 8)
)
cvpdnSessionAttrGroupRev1.setObjects(
      *(("CISCO-VPDN-MGMT-MIB", "cvpdnSessionAttrUserName"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSessionAttrState"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSessionAttrCallDuration"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSessionAttrPacketsOut"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSessionAttrBytesOut"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSessionAttrPacketsIn"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSessionAttrBytesIn"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSessionAttrDeviceType"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSessionAttrDeviceCallerId"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSessionAttrDevicePhyId"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSessionAttrMultilink"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSessionAttrModemSlotIndex"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSessionAttrModemPortIndex"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSessionAttrDS1SlotIndex"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSessionAttrDS1PortIndex"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSessionAttrDS1ChannelIndex"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSessionAttrModemCallStartTime"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSessionAttrModemCallStartIndex"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSessionAttrVirtualCircuitID"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSessionAttrSentPktsDropped"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSessionAttrRecvPktsDropped"))
)
if mibBuilder.loadTexts:
    cvpdnSessionAttrGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnSessionAttrGroupRev1.setDescription("A collection of objects providing session attributed information for multiple tunnel types.")

cvpdnNotifEnabledGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 3, 2, 9)
)
cvpdnNotifEnabledGroup.setObjects(
      *(("CISCO-VPDN-MGMT-MIB", "cvpdnSystemNotifSessionEnabled"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnNotifSessionID"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnNotifSessionEvent"))
)
if mibBuilder.loadTexts:
    cvpdnNotifEnabledGroup.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnNotifEnabledGroup.setDescription("A collection of objects indicating whether Layer 2 VPN notifications are enabled.")

cvpdnTemplateGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 3, 2, 11)
)
cvpdnTemplateGroup.setObjects(
    ("CISCO-VPDN-MGMT-MIB", "cvpdnTemplateActiveSessions")
)
if mibBuilder.loadTexts:
    cvpdnTemplateGroup.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnTemplateGroup.setDescription("A collection of objects providing VPDN template information.")

cvpdnConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 3, 2, 12)
)
cvpdnConfigGroup.setObjects(
    ("CISCO-VPDN-MGMT-MIB", "cvpdnSystemClearSessions")
)
if mibBuilder.loadTexts:
    cvpdnConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnConfigGroup.setDescription("A collection of objects providing VPDN system configuration.")

cvpdnMultilinkGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 3, 2, 13)
)
cvpdnMultilinkGroup.setObjects(
      *(("CISCO-VPDN-MGMT-MIB", "cvpdnSessionAttrMultilinkBundle"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSessionAttrMultilinkIfIndex"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnBundlesWithOneLink"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnBundlesWithTwoLinks"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnBundlesWithMoreThanTwoLinks"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnBundleLinkCount"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnBundleEndpointType"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnBundleEndpoint"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnBundlePeerIpAddrType"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnBundlePeerIpAddr"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnBundleLastChanged"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnBundleChildSessionId"))
)
if mibBuilder.loadTexts:
    cvpdnMultilinkGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cvpdnMultilinkGroup.setDescription("A collection of objects providing information about PPP multilink bundles associates with a VPDN tunnel.")

cvpdnMultilinkGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 3, 2, 14)
)
cvpdnMultilinkGroupRev1.setObjects(
      *(("CISCO-VPDN-MGMT-MIB", "cvpdnSessionAttrMultilinkBundle"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSessionAttrMultilinkIfIndex"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnBundlesWithOneLink"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnBundlesWithTwoLinks"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnBundlesWithMoreThanTwoLinks"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnBundleLinkCount"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnBundleEndpoint"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnBundlePeerIpAddrType"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnBundlePeerIpAddr"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnBundleLastChanged"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnBundleChildSessionId"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnBundleEndpointClass"))
)
if mibBuilder.loadTexts:
    cvpdnMultilinkGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnMultilinkGroupRev1.setDescription("A collection of objects providing information about PPP multilink bundles associates with a VPDN tunnel.")

cvpdnUserToFailHistInfoGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 3, 2, 15)
)
cvpdnUserToFailHistInfoGroupRev1.setObjects(
      *(("CISCO-VPDN-MGMT-MIB", "cvpdnUnameToFailHistUserId"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnUnameToFailHistLocalInitConn"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnUnameToFailHistLocalName"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnUnameToFailHistRemoteName"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnUnameToFailHistCount"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnUnameToFailHistFailTime"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnUnameToFailHistFailType"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnUnameToFailHistFailReason"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnUnameToFailHistSourceInetType"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnUnameToFailHistSourceInetAddr"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnUnameToFailHistDestInetType"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnUnameToFailHistDestInetAddr"))
)
if mibBuilder.loadTexts:
    cvpdnUserToFailHistInfoGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnUserToFailHistInfoGroupRev1.setDescription("A collection of objects providing user failure information of VPDN system.")

cvpdnTunnelAttrGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 3, 2, 16)
)
cvpdnTunnelAttrGroupRev1.setObjects(
      *(("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelAttrRemoteTunnelId"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelAttrLocalName"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelAttrRemoteName"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelAttrRemoteEndpointName"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelAttrLocalInitConnection"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelAttrOrigCause"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelAttrState"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelAttrActiveSessions"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelAttrDeniedUsers"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelAttrSoftshut"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelAttrNetworkServiceType"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelAttrLocalInetAddressType"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelAttrLocalInetAddress"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelAttrSourceInetAddressType"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelAttrSourceInetAddress"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelAttrRemoteInetAddressType"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelAttrRemoteInetAddress"))
)
if mibBuilder.loadTexts:
    cvpdnTunnelAttrGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cvpdnTunnelAttrGroupRev1.setDescription("A collection of objects providing VPDN tunnel attribute information for multiple tunnel types.")


# Notification objects

cvpdnNotifSession = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 0, 3)
)
cvpdnNotifSession.setObjects(
      *(("CISCO-VPDN-MGMT-MIB", "cvpdnNotifSessionID"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnNotifSessionEvent"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSessionAttrDevicePhyId"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSessionAttrVirtualCircuitID"))
)
if mibBuilder.loadTexts:
    cvpdnNotifSession.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cvpdnNotifSession.setDescription("Conveys an event regarding the L2X session with the indicated session ID and Xconnect VCID.")


# Notifications groups

cvpdnSessionNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 3, 2, 10)
)
cvpdnSessionNotifGroup.setObjects(
    ("CISCO-VPDN-MGMT-MIB", "cvpdnNotifSession")
)
if mibBuilder.loadTexts:
    cvpdnSessionNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cvpdnSessionNotifGroup.setDescription("A collection of objects providing basic Layer 2 VPN session notifications.")


# Agent capabilities


# Module compliance

ciscoVpdnMgmtMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 3, 1, 1)
)
ciscoVpdnMgmtMIBCompliance.setObjects(
      *(("CISCO-VPDN-MGMT-MIB", "cvpdnSystemInfoGroup"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelInfoGroup"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelSessionInfoGroup"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnUserToFailHistInfoGroup"))
)
if mibBuilder.loadTexts:
    ciscoVpdnMgmtMIBCompliance.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoVpdnMgmtMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco VPDN Management MIB")

ciscoVpdnMgmtMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 3, 1, 2)
)
ciscoVpdnMgmtMIBComplianceRev1.setObjects(
      *(("CISCO-VPDN-MGMT-MIB", "cvpdnSystemInfoGroup"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelInfoGroup"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelSessionInfoGroup"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnUserToFailHistInfoGroup"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSystemGroup"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelAttrGroup"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSessionAttrGroup"))
)
if mibBuilder.loadTexts:
    ciscoVpdnMgmtMIBComplianceRev1.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoVpdnMgmtMIBComplianceRev1.setDescription("The compliance statement for entities which implement the Cisco VPDN Management MIB")

ciscoVpdnMgmtMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 3, 1, 3)
)
ciscoVpdnMgmtMIBComplianceRev2.setObjects(
      *(("CISCO-VPDN-MGMT-MIB", "cvpdnUserToFailHistInfoGroup"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSystemGroup"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelAttrGroup"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSessionAttrGroupRev1"))
)
if mibBuilder.loadTexts:
    ciscoVpdnMgmtMIBComplianceRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoVpdnMgmtMIBComplianceRev2.setDescription("The compliance statement for entities which implement the Cisco VPDN Management MIB")

ciscoVpdnMgmtMIBComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 3, 1, 4)
)
ciscoVpdnMgmtMIBComplianceRev3.setObjects(
      *(("CISCO-VPDN-MGMT-MIB", "cvpdnUserToFailHistInfoGroup"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSystemGroup"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelAttrGroup"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSessionAttrGroupRev1"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTemplateGroup"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnNotifEnabledGroup"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSessionNotifGroup"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnConfigGroup"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnMultilinkGroup"))
)
if mibBuilder.loadTexts:
    ciscoVpdnMgmtMIBComplianceRev3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoVpdnMgmtMIBComplianceRev3.setDescription("The compliance statement for entities which implement the Cisco VPDN Management MIB")

ciscoVpdnMgmtMIBComplianceRev4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 3, 1, 5)
)
ciscoVpdnMgmtMIBComplianceRev4.setObjects(
      *(("CISCO-VPDN-MGMT-MIB", "cvpdnUserToFailHistInfoGroup"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSystemGroup"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelAttrGroup"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSessionAttrGroupRev1"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTemplateGroup"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnNotifEnabledGroup"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSessionNotifGroup"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnConfigGroup"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnMultilinkGroupRev1"))
)
if mibBuilder.loadTexts:
    ciscoVpdnMgmtMIBComplianceRev4.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoVpdnMgmtMIBComplianceRev4.setDescription("The compliance statement for entities which implement the Cisco VPDN Management MIB")

ciscoVpdnMgmtMIBComplianceRev5 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 24, 3, 1, 6)
)
ciscoVpdnMgmtMIBComplianceRev5.setObjects(
      *(("CISCO-VPDN-MGMT-MIB", "cvpdnUserToFailHistInfoGroupRev1"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSystemGroup"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTunnelAttrGroupRev1"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSessionAttrGroupRev1"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnTemplateGroup"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnNotifEnabledGroup"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnSessionNotifGroup"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnConfigGroup"),
        ("CISCO-VPDN-MGMT-MIB", "cvpdnMultilinkGroupRev1"))
)
if mibBuilder.loadTexts:
    ciscoVpdnMgmtMIBComplianceRev5.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoVpdnMgmtMIBComplianceRev5.setDescription("The compliance statement for entities which implement the Cisco VPDN Management MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-VPDN-MGMT-MIB",
    **{"TunnelType": TunnelType,
       "EndpointClass": EndpointClass,
       "ciscoVpdnMgmtMIB": ciscoVpdnMgmtMIB,
       "ciscoVpdnMgmtMIBNotifs": ciscoVpdnMgmtMIBNotifs,
       "cvpdnNotifSessionID": cvpdnNotifSessionID,
       "cvpdnNotifSessionEvent": cvpdnNotifSessionEvent,
       "cvpdnNotifSession": cvpdnNotifSession,
       "ciscoVpdnMgmtMIBObjects": ciscoVpdnMgmtMIBObjects,
       "cvpdnSystemInfo": cvpdnSystemInfo,
       "cvpdnTunnelTotal": cvpdnTunnelTotal,
       "cvpdnSessionTotal": cvpdnSessionTotal,
       "cvpdnDeniedUsersTotal": cvpdnDeniedUsersTotal,
       "cvpdnSystemTable": cvpdnSystemTable,
       "cvpdnSystemEntry": cvpdnSystemEntry,
       "cvpdnSystemTunnelType": cvpdnSystemTunnelType,
       "cvpdnSystemTunnelTotal": cvpdnSystemTunnelTotal,
       "cvpdnSystemSessionTotal": cvpdnSystemSessionTotal,
       "cvpdnSystemDeniedUsersTotal": cvpdnSystemDeniedUsersTotal,
       "cvpdnSystemInitialConnReq": cvpdnSystemInitialConnReq,
       "cvpdnSystemSuccessConnReq": cvpdnSystemSuccessConnReq,
       "cvpdnSystemFailedConnReq": cvpdnSystemFailedConnReq,
       "cvpdnSystemNotifSessionEnabled": cvpdnSystemNotifSessionEnabled,
       "cvpdnSystemClearSessions": cvpdnSystemClearSessions,
       "cvpdnTunnelInfo": cvpdnTunnelInfo,
       "cvpdnTunnelTable": cvpdnTunnelTable,
       "cvpdnTunnelEntry": cvpdnTunnelEntry,
       "cvpdnTunnelTunnelId": cvpdnTunnelTunnelId,
       "cvpdnTunnelRemoteTunnelId": cvpdnTunnelRemoteTunnelId,
       "cvpdnTunnelLocalName": cvpdnTunnelLocalName,
       "cvpdnTunnelRemoteName": cvpdnTunnelRemoteName,
       "cvpdnTunnelRemoteEndpointName": cvpdnTunnelRemoteEndpointName,
       "cvpdnTunnelLocalInitConnection": cvpdnTunnelLocalInitConnection,
       "cvpdnTunnelOrigCause": cvpdnTunnelOrigCause,
       "cvpdnTunnelState": cvpdnTunnelState,
       "cvpdnTunnelActiveSessions": cvpdnTunnelActiveSessions,
       "cvpdnTunnelDeniedUsers": cvpdnTunnelDeniedUsers,
       "cvpdnTunnelSoftshut": cvpdnTunnelSoftshut,
       "cvpdnTunnelNetworkServiceType": cvpdnTunnelNetworkServiceType,
       "cvpdnTunnelLocalIpAddress": cvpdnTunnelLocalIpAddress,
       "cvpdnTunnelSourceIpAddress": cvpdnTunnelSourceIpAddress,
       "cvpdnTunnelRemoteIpAddress": cvpdnTunnelRemoteIpAddress,
       "cvpdnTunnelAttrTable": cvpdnTunnelAttrTable,
       "cvpdnTunnelAttrEntry": cvpdnTunnelAttrEntry,
       "cvpdnTunnelAttrTunnelId": cvpdnTunnelAttrTunnelId,
       "cvpdnTunnelAttrRemoteTunnelId": cvpdnTunnelAttrRemoteTunnelId,
       "cvpdnTunnelAttrLocalName": cvpdnTunnelAttrLocalName,
       "cvpdnTunnelAttrRemoteName": cvpdnTunnelAttrRemoteName,
       "cvpdnTunnelAttrRemoteEndpointName": cvpdnTunnelAttrRemoteEndpointName,
       "cvpdnTunnelAttrLocalInitConnection": cvpdnTunnelAttrLocalInitConnection,
       "cvpdnTunnelAttrOrigCause": cvpdnTunnelAttrOrigCause,
       "cvpdnTunnelAttrState": cvpdnTunnelAttrState,
       "cvpdnTunnelAttrActiveSessions": cvpdnTunnelAttrActiveSessions,
       "cvpdnTunnelAttrDeniedUsers": cvpdnTunnelAttrDeniedUsers,
       "cvpdnTunnelAttrSoftshut": cvpdnTunnelAttrSoftshut,
       "cvpdnTunnelAttrNetworkServiceType": cvpdnTunnelAttrNetworkServiceType,
       "cvpdnTunnelAttrLocalIpAddress": cvpdnTunnelAttrLocalIpAddress,
       "cvpdnTunnelAttrSourceIpAddress": cvpdnTunnelAttrSourceIpAddress,
       "cvpdnTunnelAttrRemoteIpAddress": cvpdnTunnelAttrRemoteIpAddress,
       "cvpdnTunnelAttrLocalInetAddressType": cvpdnTunnelAttrLocalInetAddressType,
       "cvpdnTunnelAttrLocalInetAddress": cvpdnTunnelAttrLocalInetAddress,
       "cvpdnTunnelAttrSourceInetAddressType": cvpdnTunnelAttrSourceInetAddressType,
       "cvpdnTunnelAttrSourceInetAddress": cvpdnTunnelAttrSourceInetAddress,
       "cvpdnTunnelAttrRemoteInetAddressType": cvpdnTunnelAttrRemoteInetAddressType,
       "cvpdnTunnelAttrRemoteInetAddress": cvpdnTunnelAttrRemoteInetAddress,
       "cvpdnTunnelSessionInfo": cvpdnTunnelSessionInfo,
       "cvpdnTunnelSessionTable": cvpdnTunnelSessionTable,
       "cvpdnTunnelSessionEntry": cvpdnTunnelSessionEntry,
       "cvpdnTunnelSessionId": cvpdnTunnelSessionId,
       "cvpdnTunnelSessionUserName": cvpdnTunnelSessionUserName,
       "cvpdnTunnelSessionState": cvpdnTunnelSessionState,
       "cvpdnTunnelSessionCallDuration": cvpdnTunnelSessionCallDuration,
       "cvpdnTunnelSessionPacketsOut": cvpdnTunnelSessionPacketsOut,
       "cvpdnTunnelSessionBytesOut": cvpdnTunnelSessionBytesOut,
       "cvpdnTunnelSessionPacketsIn": cvpdnTunnelSessionPacketsIn,
       "cvpdnTunnelSessionBytesIn": cvpdnTunnelSessionBytesIn,
       "cvpdnTunnelSessionDeviceType": cvpdnTunnelSessionDeviceType,
       "cvpdnTunnelSessionDeviceCallerId": cvpdnTunnelSessionDeviceCallerId,
       "cvpdnTunnelSessionDevicePhyId": cvpdnTunnelSessionDevicePhyId,
       "cvpdnTunnelSessionMultilink": cvpdnTunnelSessionMultilink,
       "cvpdnTunnelSessionModemSlotIndex": cvpdnTunnelSessionModemSlotIndex,
       "cvpdnTunnelSessionModemPortIndex": cvpdnTunnelSessionModemPortIndex,
       "cvpdnTunnelSessionDS1SlotIndex": cvpdnTunnelSessionDS1SlotIndex,
       "cvpdnTunnelSessionDS1PortIndex": cvpdnTunnelSessionDS1PortIndex,
       "cvpdnTunnelSessionDS1ChannelIndex": cvpdnTunnelSessionDS1ChannelIndex,
       "cvpdnTunnelSessionModemCallStartTime": cvpdnTunnelSessionModemCallStartTime,
       "cvpdnTunnelSessionModemCallStartIndex": cvpdnTunnelSessionModemCallStartIndex,
       "cvpdnSessionAttrTable": cvpdnSessionAttrTable,
       "cvpdnSessionAttrEntry": cvpdnSessionAttrEntry,
       "cvpdnSessionAttrSessionId": cvpdnSessionAttrSessionId,
       "cvpdnSessionAttrUserName": cvpdnSessionAttrUserName,
       "cvpdnSessionAttrState": cvpdnSessionAttrState,
       "cvpdnSessionAttrCallDuration": cvpdnSessionAttrCallDuration,
       "cvpdnSessionAttrPacketsOut": cvpdnSessionAttrPacketsOut,
       "cvpdnSessionAttrBytesOut": cvpdnSessionAttrBytesOut,
       "cvpdnSessionAttrPacketsIn": cvpdnSessionAttrPacketsIn,
       "cvpdnSessionAttrBytesIn": cvpdnSessionAttrBytesIn,
       "cvpdnSessionAttrDeviceType": cvpdnSessionAttrDeviceType,
       "cvpdnSessionAttrDeviceCallerId": cvpdnSessionAttrDeviceCallerId,
       "cvpdnSessionAttrDevicePhyId": cvpdnSessionAttrDevicePhyId,
       "cvpdnSessionAttrMultilink": cvpdnSessionAttrMultilink,
       "cvpdnSessionAttrModemSlotIndex": cvpdnSessionAttrModemSlotIndex,
       "cvpdnSessionAttrModemPortIndex": cvpdnSessionAttrModemPortIndex,
       "cvpdnSessionAttrDS1SlotIndex": cvpdnSessionAttrDS1SlotIndex,
       "cvpdnSessionAttrDS1PortIndex": cvpdnSessionAttrDS1PortIndex,
       "cvpdnSessionAttrDS1ChannelIndex": cvpdnSessionAttrDS1ChannelIndex,
       "cvpdnSessionAttrModemCallStartTime": cvpdnSessionAttrModemCallStartTime,
       "cvpdnSessionAttrModemCallStartIndex": cvpdnSessionAttrModemCallStartIndex,
       "cvpdnSessionAttrVirtualCircuitID": cvpdnSessionAttrVirtualCircuitID,
       "cvpdnSessionAttrSentPktsDropped": cvpdnSessionAttrSentPktsDropped,
       "cvpdnSessionAttrRecvPktsDropped": cvpdnSessionAttrRecvPktsDropped,
       "cvpdnSessionAttrMultilinkBundle": cvpdnSessionAttrMultilinkBundle,
       "cvpdnSessionAttrMultilinkIfIndex": cvpdnSessionAttrMultilinkIfIndex,
       "cvpdnUserToFailHistInfo": cvpdnUserToFailHistInfo,
       "cvpdnUserToFailHistInfoTable": cvpdnUserToFailHistInfoTable,
       "cvpdnUserToFailHistInfoEntry": cvpdnUserToFailHistInfoEntry,
       "cvpdnUnameToFailHistUname": cvpdnUnameToFailHistUname,
       "cvpdnUnameToFailHistTunnelId": cvpdnUnameToFailHistTunnelId,
       "cvpdnUnameToFailHistUserId": cvpdnUnameToFailHistUserId,
       "cvpdnUnameToFailHistLocalInitConn": cvpdnUnameToFailHistLocalInitConn,
       "cvpdnUnameToFailHistLocalName": cvpdnUnameToFailHistLocalName,
       "cvpdnUnameToFailHistRemoteName": cvpdnUnameToFailHistRemoteName,
       "cvpdnUnameToFailHistSourceIp": cvpdnUnameToFailHistSourceIp,
       "cvpdnUnameToFailHistDestIp": cvpdnUnameToFailHistDestIp,
       "cvpdnUnameToFailHistCount": cvpdnUnameToFailHistCount,
       "cvpdnUnameToFailHistFailTime": cvpdnUnameToFailHistFailTime,
       "cvpdnUnameToFailHistFailType": cvpdnUnameToFailHistFailType,
       "cvpdnUnameToFailHistFailReason": cvpdnUnameToFailHistFailReason,
       "cvpdnUnameToFailHistSourceInetType": cvpdnUnameToFailHistSourceInetType,
       "cvpdnUnameToFailHistSourceInetAddr": cvpdnUnameToFailHistSourceInetAddr,
       "cvpdnUnameToFailHistDestInetType": cvpdnUnameToFailHistDestInetType,
       "cvpdnUnameToFailHistDestInetAddr": cvpdnUnameToFailHistDestInetAddr,
       "cvpdnTemplateInfo": cvpdnTemplateInfo,
       "cvpdnTemplateTable": cvpdnTemplateTable,
       "cvpdnTemplateEntry": cvpdnTemplateEntry,
       "cvpdnTemplateName": cvpdnTemplateName,
       "cvpdnTemplateActiveSessions": cvpdnTemplateActiveSessions,
       "cvpdnMultilinkInfo": cvpdnMultilinkInfo,
       "cvpdnBundlesWithOneLink": cvpdnBundlesWithOneLink,
       "cvpdnBundlesWithTwoLinks": cvpdnBundlesWithTwoLinks,
       "cvpdnBundlesWithMoreThanTwoLinks": cvpdnBundlesWithMoreThanTwoLinks,
       "cvpdnBundleTable": cvpdnBundleTable,
       "cvpdnBundleEntry": cvpdnBundleEntry,
       "cvpdnBundleName": cvpdnBundleName,
       "cvpdnBundleLinkCount": cvpdnBundleLinkCount,
       "cvpdnBundleEndpointType": cvpdnBundleEndpointType,
       "cvpdnBundleEndpoint": cvpdnBundleEndpoint,
       "cvpdnBundlePeerIpAddrType": cvpdnBundlePeerIpAddrType,
       "cvpdnBundlePeerIpAddr": cvpdnBundlePeerIpAddr,
       "cvpdnBundleEndpointClass": cvpdnBundleEndpointClass,
       "cvpdnBundleLastChanged": cvpdnBundleLastChanged,
       "cvpdnBundleChildTable": cvpdnBundleChildTable,
       "cvpdnBundleChildEntry": cvpdnBundleChildEntry,
       "cvpdnBundleChildTunnelType": cvpdnBundleChildTunnelType,
       "cvpdnBundleChildTunnelId": cvpdnBundleChildTunnelId,
       "cvpdnBundleChildSessionId": cvpdnBundleChildSessionId,
       "ciscoVpdnMgmtMIBConformance": ciscoVpdnMgmtMIBConformance,
       "ciscoVpdnMgmtMIBCompliances": ciscoVpdnMgmtMIBCompliances,
       "ciscoVpdnMgmtMIBCompliance": ciscoVpdnMgmtMIBCompliance,
       "ciscoVpdnMgmtMIBComplianceRev1": ciscoVpdnMgmtMIBComplianceRev1,
       "ciscoVpdnMgmtMIBComplianceRev2": ciscoVpdnMgmtMIBComplianceRev2,
       "ciscoVpdnMgmtMIBComplianceRev3": ciscoVpdnMgmtMIBComplianceRev3,
       "ciscoVpdnMgmtMIBComplianceRev4": ciscoVpdnMgmtMIBComplianceRev4,
       "ciscoVpdnMgmtMIBComplianceRev5": ciscoVpdnMgmtMIBComplianceRev5,
       "ciscoVpdnMgmtMIBGroups": ciscoVpdnMgmtMIBGroups,
       "cvpdnSystemInfoGroup": cvpdnSystemInfoGroup,
       "cvpdnTunnelInfoGroup": cvpdnTunnelInfoGroup,
       "cvpdnTunnelSessionInfoGroup": cvpdnTunnelSessionInfoGroup,
       "cvpdnUserToFailHistInfoGroup": cvpdnUserToFailHistInfoGroup,
       "cvpdnSystemGroup": cvpdnSystemGroup,
       "cvpdnTunnelAttrGroup": cvpdnTunnelAttrGroup,
       "cvpdnSessionAttrGroup": cvpdnSessionAttrGroup,
       "cvpdnSessionAttrGroupRev1": cvpdnSessionAttrGroupRev1,
       "cvpdnNotifEnabledGroup": cvpdnNotifEnabledGroup,
       "cvpdnSessionNotifGroup": cvpdnSessionNotifGroup,
       "cvpdnTemplateGroup": cvpdnTemplateGroup,
       "cvpdnConfigGroup": cvpdnConfigGroup,
       "cvpdnMultilinkGroup": cvpdnMultilinkGroup,
       "cvpdnMultilinkGroupRev1": cvpdnMultilinkGroupRev1,
       "cvpdnUserToFailHistInfoGroupRev1": cvpdnUserToFailHistInfoGroupRev1,
       "cvpdnTunnelAttrGroupRev1": cvpdnTunnelAttrGroupRev1}
)
