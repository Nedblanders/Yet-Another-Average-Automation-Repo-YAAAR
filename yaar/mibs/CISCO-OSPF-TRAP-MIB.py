# SNMP MIB module (CISCO-OSPF-TRAP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-OSPF-TRAP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:55:00 2026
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

(cospfAreaNssaTranslatorState,
 cospfLsdbType,
 cospfShamLinkAreaId,
 cospfShamLinkLocalIpAddress,
 cospfShamLinkNbrArea,
 cospfShamLinkNbrIpAddr,
 cospfShamLinkNbrIpAddrType,
 cospfShamLinkNbrRtrId,
 cospfShamLinkNbrState,
 cospfShamLinkNeighborId,
 cospfShamLinkState,
 cospfShamLinksAreaId,
 cospfShamLinksLocalIpAddr,
 cospfShamLinksLocalIpAddrType,
 cospfShamLinksRemoteIpAddr,
 cospfShamLinksRemoteIpAddrType,
 cospfShamLinksState) = mibBuilder.importSymbols(
    "CISCO-OSPF-MIB",
    "cospfAreaNssaTranslatorState",
    "cospfLsdbType",
    "cospfShamLinkAreaId",
    "cospfShamLinkLocalIpAddress",
    "cospfShamLinkNbrArea",
    "cospfShamLinkNbrIpAddr",
    "cospfShamLinkNbrIpAddrType",
    "cospfShamLinkNbrRtrId",
    "cospfShamLinkNbrState",
    "cospfShamLinkNeighborId",
    "cospfShamLinkState",
    "cospfShamLinksAreaId",
    "cospfShamLinksLocalIpAddr",
    "cospfShamLinksLocalIpAddrType",
    "cospfShamLinksRemoteIpAddr",
    "cospfShamLinksRemoteIpAddrType",
    "cospfShamLinksState")

(ciscoExperiment,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoExperiment")

(ospfAddressLessIf,
 ospfAreaId,
 ospfIfIpAddress,
 ospfLsdbAreaId,
 ospfLsdbLsid,
 ospfLsdbRouterId,
 ospfNbrRtrId,
 ospfRouterId,
 ospfVirtIfAreaId,
 ospfVirtIfNeighbor) = mibBuilder.importSymbols(
    "OSPF-MIB",
    "ospfAddressLessIf",
    "ospfAreaId",
    "ospfIfIpAddress",
    "ospfLsdbAreaId",
    "ospfLsdbLsid",
    "ospfLsdbRouterId",
    "ospfNbrRtrId",
    "ospfRouterId",
    "ospfVirtIfAreaId",
    "ospfVirtIfNeighbor")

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

ciscoOspfTrapMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 101)
)
if mibBuilder.loadTexts:
    ciscoOspfTrapMIB.setRevisions(
        ("2003-07-18 00:00",
         "2003-02-27 00:00")
    )
if mibBuilder.loadTexts:
    ciscoOspfTrapMIB.setLastUpdated("200307180000Z")
if mibBuilder.loadTexts:
    ciscoOspfTrapMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoOspfTrapMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-ospf@cisco.com")
if mibBuilder.loadTexts:
    ciscoOspfTrapMIB.setDescription("This MIB module describes new/modified notification objects/events, which are defined in the latest version for OSPF MIB IETF draft draftietf-ospf-mib-update-05.txt. Support for OSPF Sham link is also added")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoOspfTrapMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoOspfTrapMIBNotifs = _CiscoOspfTrapMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 101, 0)
)
_CiscoOspfTrapMIBObjects_ObjectIdentity = ObjectIdentity
ciscoOspfTrapMIBObjects = _CiscoOspfTrapMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 101, 1)
)
_CospfTrapControl_ObjectIdentity = ObjectIdentity
cospfTrapControl = _CospfTrapControl_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 101, 1, 1)
)


class _CospfSetTrap_Type(Bits):
    """Custom type cospfSetTrap based on Bits"""
    namedValues = NamedValues(
        *(("ifConfigError", 0),
          ("virtIfConfigError", 1),
          ("retransmit", 2),
          ("virtRetransmit", 3),
          ("originateLsa", 4),
          ("originateMaxAgeLsa", 5),
          ("nssaTranslatorStatusChange", 6),
          ("shamLinkStateChange", 7),
          ("shamLinkNbrStateChange", 8),
          ("shamLinkConfigError", 9),
          ("shamLinkAuthFailure", 10),
          ("shamLinkRxBadPacket", 11),
          ("shamLinkTxRetransmit", 12),
          ("shamLinksStateChange", 13))
    )

_CospfSetTrap_Type.__name__ = "Bits"
_CospfSetTrap_Object = MibScalar
cospfSetTrap = _CospfSetTrap_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 101, 1, 1, 1),
    _CospfSetTrap_Type()
)
cospfSetTrap.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cospfSetTrap.setStatus("current")
if mibBuilder.loadTexts:
    cospfSetTrap.setDescription("An octet string serving as a bit map for the trap events defined by the OSPF traps in this MIB. This object is used to enable and disable specific OSPF traps where a 1 in the corresponding bit field represents enabled.")


class _CospfConfigErrorType_Type(Integer32):
    """Custom type cospfConfigErrorType based on Integer32"""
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
              13)
        )
    )
    namedValues = NamedValues(
        *(("badVersion", 1),
          ("areaMismatch", 2),
          ("unknownNbmaNbr", 3),
          ("unknownVirtualNbr", 4),
          ("authTypeMismatch", 5),
          ("authFailure", 6),
          ("netMaskMismatch", 7),
          ("helloIntervalMismatch", 8),
          ("deadIntervalMismatch", 9),
          ("optionMismatch", 10),
          ("mtuMismatch", 11),
          ("noError", 12),
          ("unknownShamLinkNbr", 13))
    )


_CospfConfigErrorType_Type.__name__ = "Integer32"
_CospfConfigErrorType_Object = MibScalar
cospfConfigErrorType = _CospfConfigErrorType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 101, 1, 1, 2),
    _CospfConfigErrorType_Type()
)
cospfConfigErrorType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cospfConfigErrorType.setStatus("current")
if mibBuilder.loadTexts:
    cospfConfigErrorType.setDescription("Potential types of configuration conflicts. Used by the cospfConfigError and cospfConfigVirtError traps. When the last value of a trap using this object is needed, but no traps of that type have been sent, this value pertaining to this object should be returned as noError.")


class _CospfPacketType_Type(Integer32):
    """Custom type cospfPacketType based on Integer32"""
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
        *(("hello", 1),
          ("dbDescript", 2),
          ("lsReq", 3),
          ("lsUpdate", 4),
          ("lsAck", 5),
          ("nullPacket", 6))
    )


_CospfPacketType_Type.__name__ = "Integer32"
_CospfPacketType_Object = MibScalar
cospfPacketType = _CospfPacketType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 101, 1, 1, 3),
    _CospfPacketType_Type()
)
cospfPacketType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cospfPacketType.setStatus("current")
if mibBuilder.loadTexts:
    cospfPacketType.setDescription("OSPF packet types. When the last value of a trap using this object is needed, but no traps of that type have been sent, this value pertaining to this object should be returned as nullPacket.")
_CospfPacketSrc_Type = IpAddress
_CospfPacketSrc_Object = MibScalar
cospfPacketSrc = _CospfPacketSrc_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 101, 1, 1, 4),
    _CospfPacketSrc_Type()
)
cospfPacketSrc.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cospfPacketSrc.setStatus("current")
if mibBuilder.loadTexts:
    cospfPacketSrc.setDescription("The IP address of an inbound packet that can- not be identified by a neighbor instance. When the last value of a trap using this object is needed, but no traps of that type have been sent, this value pertaining to this object should be returned as 0.0.0.0.")
_CiscoOspfTrapMIBConform_ObjectIdentity = ObjectIdentity
ciscoOspfTrapMIBConform = _CiscoOspfTrapMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 101, 2)
)
_CiscoOspfTrapMIBGroups_ObjectIdentity = ObjectIdentity
ciscoOspfTrapMIBGroups = _CiscoOspfTrapMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 101, 2, 1)
)
_CiscoOspfTrapMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoOspfTrapMIBCompliances = _CiscoOspfTrapMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 101, 2, 2)
)

# Managed Objects groups

ciscoOspfTrapControlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 101, 2, 1, 2)
)
ciscoOspfTrapControlGroup.setObjects(
      *(("CISCO-OSPF-TRAP-MIB", "cospfSetTrap"),
        ("CISCO-OSPF-TRAP-MIB", "cospfConfigErrorType"),
        ("CISCO-OSPF-TRAP-MIB", "cospfPacketType"),
        ("CISCO-OSPF-TRAP-MIB", "cospfPacketSrc"))
)
if mibBuilder.loadTexts:
    ciscoOspfTrapControlGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoOspfTrapControlGroup.setDescription("These objects are required to control traps from OSPF systems.")


# Notification objects

cospfIfConfigError = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 101, 0, 1)
)
cospfIfConfigError.setObjects(
      *(("OSPF-MIB", "ospfRouterId"),
        ("OSPF-MIB", "ospfIfIpAddress"),
        ("OSPF-MIB", "ospfAddressLessIf"),
        ("CISCO-OSPF-TRAP-MIB", "cospfPacketSrc"),
        ("CISCO-OSPF-TRAP-MIB", "cospfConfigErrorType"),
        ("CISCO-OSPF-TRAP-MIB", "cospfPacketType"))
)
if mibBuilder.loadTexts:
    cospfIfConfigError.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cospfIfConfigError.setDescription("A cospfIfConfigError trap signifies that a packet with mismatched parameter MTU has been received on a non-virtual interface from a router.")

cospfVirtIfConfigError = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 101, 0, 2)
)
cospfVirtIfConfigError.setObjects(
      *(("OSPF-MIB", "ospfRouterId"),
        ("OSPF-MIB", "ospfVirtIfAreaId"),
        ("OSPF-MIB", "ospfVirtIfNeighbor"),
        ("CISCO-OSPF-TRAP-MIB", "cospfConfigErrorType"),
        ("CISCO-OSPF-TRAP-MIB", "cospfPacketType"))
)
if mibBuilder.loadTexts:
    cospfVirtIfConfigError.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cospfVirtIfConfigError.setDescription("A cospfVirtIfConfigError trap signifies that a packet with mismatched parameter MTU has been received on a virtual interface from a router.")

cospfTxRetransmit = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 101, 0, 3)
)
cospfTxRetransmit.setObjects(
      *(("OSPF-MIB", "ospfRouterId"),
        ("OSPF-MIB", "ospfIfIpAddress"),
        ("OSPF-MIB", "ospfAddressLessIf"),
        ("OSPF-MIB", "ospfNbrRtrId"),
        ("CISCO-OSPF-TRAP-MIB", "cospfPacketType"),
        ("CISCO-OSPF-MIB", "cospfLsdbType"),
        ("OSPF-MIB", "ospfLsdbLsid"),
        ("OSPF-MIB", "ospfLsdbRouterId"))
)
if mibBuilder.loadTexts:
    cospfTxRetransmit.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cospfTxRetransmit.setDescription("A cospfTxRetransmit trap signifies than an OSPF packet, which has been associated with an Opaque LSA LSDB Entry, has been retransmitted on a non-virtual interface.")

cospfVirtIfTxRetransmit = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 101, 0, 4)
)
cospfVirtIfTxRetransmit.setObjects(
      *(("OSPF-MIB", "ospfRouterId"),
        ("OSPF-MIB", "ospfVirtIfAreaId"),
        ("OSPF-MIB", "ospfVirtIfNeighbor"),
        ("CISCO-OSPF-TRAP-MIB", "cospfPacketType"),
        ("CISCO-OSPF-MIB", "cospfLsdbType"),
        ("OSPF-MIB", "ospfLsdbLsid"),
        ("OSPF-MIB", "ospfLsdbRouterId"))
)
if mibBuilder.loadTexts:
    cospfVirtIfTxRetransmit.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cospfVirtIfTxRetransmit.setDescription("A cospfVirtTxRetransmit trap signifies than an OSPF packet, which has been associated with an Opaque LSA LSDB Entry, has been retransmitted on a non-virtual interface.")

cospfOriginateLsa = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 101, 0, 5)
)
cospfOriginateLsa.setObjects(
      *(("OSPF-MIB", "ospfRouterId"),
        ("OSPF-MIB", "ospfLsdbAreaId"),
        ("CISCO-OSPF-MIB", "cospfLsdbType"),
        ("OSPF-MIB", "ospfLsdbLsid"),
        ("OSPF-MIB", "ospfLsdbRouterId"))
)
if mibBuilder.loadTexts:
    cospfOriginateLsa.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cospfOriginateLsa.setDescription("A cospfOriginateLsa trap signifies that a new Opaque LSA has been originated by this router. This trap should not be invoked for simple refreshes of LSAs (which happesn every 30 minutes), but instead will only be invoked when an LSA is (re)originated due to a topology change. Additionally, this trap does not include LSAs that are being flushed because they have reached MaxAge.")

cospfMaxAgeLsa = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 101, 0, 6)
)
cospfMaxAgeLsa.setObjects(
      *(("OSPF-MIB", "ospfRouterId"),
        ("OSPF-MIB", "ospfLsdbAreaId"),
        ("CISCO-OSPF-MIB", "cospfLsdbType"),
        ("OSPF-MIB", "ospfLsdbLsid"),
        ("CISCO-OSPF-MIB", "cospfLsdbType"),
        ("OSPF-MIB", "ospfLsdbRouterId"))
)
if mibBuilder.loadTexts:
    cospfMaxAgeLsa.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cospfMaxAgeLsa.setDescription("A cospfMaxAgeLsa trap signifies that one of the Opaque LSAs in the router's link-state database has aged to MaxAge.")

cospfNssaTranslatorStatusChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 101, 0, 7)
)
cospfNssaTranslatorStatusChange.setObjects(
      *(("OSPF-MIB", "ospfRouterId"),
        ("OSPF-MIB", "ospfAreaId"),
        ("CISCO-OSPF-MIB", "cospfAreaNssaTranslatorState"))
)
if mibBuilder.loadTexts:
    cospfNssaTranslatorStatusChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cospfNssaTranslatorStatusChange.setDescription("A cospfNssaTranslatorStatusChange trap indicates that there has been a change in the router's ability to translate OSPF type-7 LSAs into OSPF type-5 LSAs. This trap should be generated when the Translator Status transitions from or to any defined status on a per area basis.")

cospfShamLinkStateChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 101, 0, 8)
)
cospfShamLinkStateChange.setObjects(
      *(("OSPF-MIB", "ospfRouterId"),
        ("CISCO-OSPF-MIB", "cospfShamLinkAreaId"),
        ("CISCO-OSPF-MIB", "cospfShamLinkLocalIpAddress"),
        ("CISCO-OSPF-MIB", "cospfShamLinkNeighborId"),
        ("CISCO-OSPF-MIB", "cospfShamLinkState"))
)
if mibBuilder.loadTexts:
    cospfShamLinkStateChange.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cospfShamLinkStateChange.setDescription("A ospfShamLinkStateChange trap signifies that there has been a change in the state of a Sham Link OSPF interface. This trap should be generated when the interface state regresses from Point-to-Point to Down or progresses to Down to Point-to-Point. This trap has been deprecated by cospfShamLinksStateChange.")

cospfShamLinkNbrStateChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 101, 0, 9)
)
cospfShamLinkNbrStateChange.setObjects(
      *(("OSPF-MIB", "ospfRouterId"),
        ("CISCO-OSPF-MIB", "cospfShamLinkNbrArea"),
        ("CISCO-OSPF-MIB", "cospfShamLinksLocalIpAddrType"),
        ("CISCO-OSPF-MIB", "cospfShamLinksLocalIpAddr"),
        ("CISCO-OSPF-MIB", "cospfShamLinkNbrIpAddrType"),
        ("CISCO-OSPF-MIB", "cospfShamLinkNbrIpAddr"),
        ("CISCO-OSPF-MIB", "cospfShamLinkNbrRtrId"),
        ("CISCO-OSPF-MIB", "cospfShamLinkNbrState"))
)
if mibBuilder.loadTexts:
    cospfShamLinkNbrStateChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cospfShamLinkNbrStateChange.setDescription("A cospfShamLinkNbrStateChange trap signifies that there has been a change in the state of a sham link OSPF neighbor. This trap should be generated when the neighbor state regresses (e.g., goes from Attempt or Full to 1-Way or Down) or progresses to a terminal state (e.g., Full).")

cospfShamLinkConfigError = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 101, 0, 10)
)
cospfShamLinkConfigError.setObjects(
      *(("OSPF-MIB", "ospfRouterId"),
        ("CISCO-OSPF-MIB", "cospfShamLinksAreaId"),
        ("CISCO-OSPF-MIB", "cospfShamLinksLocalIpAddrType"),
        ("CISCO-OSPF-MIB", "cospfShamLinksLocalIpAddr"),
        ("CISCO-OSPF-MIB", "cospfShamLinksRemoteIpAddrType"),
        ("CISCO-OSPF-MIB", "cospfShamLinksRemoteIpAddr"),
        ("CISCO-OSPF-TRAP-MIB", "cospfConfigErrorType"),
        ("CISCO-OSPF-TRAP-MIB", "cospfPacketType"))
)
if mibBuilder.loadTexts:
    cospfShamLinkConfigError.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cospfShamLinkConfigError.setDescription("A cospfShamLinkConfigError signifies that a packet has been received on a sham link from a router whose configuration parameters conflict with this router's configuration parameters.")

cospfShamLinkAuthFailure = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 101, 0, 11)
)
cospfShamLinkAuthFailure.setObjects(
      *(("OSPF-MIB", "ospfRouterId"),
        ("CISCO-OSPF-MIB", "cospfShamLinksAreaId"),
        ("CISCO-OSPF-MIB", "cospfShamLinksLocalIpAddrType"),
        ("CISCO-OSPF-MIB", "cospfShamLinksLocalIpAddr"),
        ("CISCO-OSPF-MIB", "cospfShamLinksRemoteIpAddrType"),
        ("CISCO-OSPF-MIB", "cospfShamLinksRemoteIpAddr"),
        ("CISCO-OSPF-TRAP-MIB", "cospfConfigErrorType"),
        ("CISCO-OSPF-TRAP-MIB", "cospfPacketType"))
)
if mibBuilder.loadTexts:
    cospfShamLinkAuthFailure.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cospfShamLinkAuthFailure.setDescription("A cospfShamLinkAuthFailure trap signifies that a packet has been received on a sham link from a router whose authentication key or authentication type conflicts with this router's authentication key and authentication type.")

cospfShamLinkRxBadPacket = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 101, 0, 12)
)
cospfShamLinkRxBadPacket.setObjects(
      *(("OSPF-MIB", "ospfRouterId"),
        ("CISCO-OSPF-MIB", "cospfShamLinksAreaId"),
        ("CISCO-OSPF-MIB", "cospfShamLinksLocalIpAddrType"),
        ("CISCO-OSPF-MIB", "cospfShamLinksLocalIpAddr"),
        ("CISCO-OSPF-MIB", "cospfShamLinksRemoteIpAddrType"),
        ("CISCO-OSPF-MIB", "cospfShamLinksRemoteIpAddr"),
        ("CISCO-OSPF-TRAP-MIB", "cospfPacketType"))
)
if mibBuilder.loadTexts:
    cospfShamLinkRxBadPacket.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cospfShamLinkRxBadPacket.setDescription("A cospfShamLinkRxBadPacket trap signifies that an OSPF packet has been received on a sham link that cannot be parsed.")

cospfShamLinkTxRetransmit = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 101, 0, 13)
)
cospfShamLinkTxRetransmit.setObjects(
      *(("OSPF-MIB", "ospfRouterId"),
        ("CISCO-OSPF-MIB", "cospfShamLinksAreaId"),
        ("CISCO-OSPF-MIB", "cospfShamLinksLocalIpAddrType"),
        ("CISCO-OSPF-MIB", "cospfShamLinksLocalIpAddr"),
        ("CISCO-OSPF-MIB", "cospfShamLinksRemoteIpAddrType"),
        ("CISCO-OSPF-MIB", "cospfShamLinksRemoteIpAddr"),
        ("CISCO-OSPF-TRAP-MIB", "cospfPacketType"),
        ("CISCO-OSPF-MIB", "cospfLsdbType"),
        ("OSPF-MIB", "ospfLsdbLsid"),
        ("OSPF-MIB", "ospfLsdbRouterId"))
)
if mibBuilder.loadTexts:
    cospfShamLinkTxRetransmit.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cospfShamLinkTxRetransmit.setDescription("A cospfShamLinkTxRetransmit trap signifies that an OSPF packet has been retransmitted on a sham link. All packets that may be retransmitted are associated with an LSDB entry. The LS type, LS ID, and Router ID are used identify the LSDB entry.")

cospfShamLinksStateChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 101, 0, 14)
)
cospfShamLinksStateChange.setObjects(
      *(("OSPF-MIB", "ospfRouterId"),
        ("CISCO-OSPF-MIB", "cospfShamLinksAreaId"),
        ("CISCO-OSPF-MIB", "cospfShamLinksLocalIpAddrType"),
        ("CISCO-OSPF-MIB", "cospfShamLinksLocalIpAddr"),
        ("CISCO-OSPF-MIB", "cospfShamLinksRemoteIpAddrType"),
        ("CISCO-OSPF-MIB", "cospfShamLinksRemoteIpAddr"),
        ("CISCO-OSPF-MIB", "cospfShamLinksState"))
)
if mibBuilder.loadTexts:
    cospfShamLinksStateChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cospfShamLinksStateChange.setDescription("A ospfShamLinkStateChange trap signifies that there has been a change in the state of a Sham Link OSPF interface. This trap should be generated when the interface state regresses from Point-to-Point to Down or progresses to Down to Point-to-Point.")


# Notifications groups

ciscoOspfTrapEventGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 101, 2, 1, 1)
)
ciscoOspfTrapEventGroup.setObjects(
      *(("CISCO-OSPF-TRAP-MIB", "cospfIfConfigError"),
        ("CISCO-OSPF-TRAP-MIB", "cospfVirtIfConfigError"),
        ("CISCO-OSPF-TRAP-MIB", "cospfTxRetransmit"),
        ("CISCO-OSPF-TRAP-MIB", "cospfVirtIfTxRetransmit"),
        ("CISCO-OSPF-TRAP-MIB", "cospfOriginateLsa"),
        ("CISCO-OSPF-TRAP-MIB", "cospfMaxAgeLsa"),
        ("CISCO-OSPF-TRAP-MIB", "cospfNssaTranslatorStatusChange"),
        ("CISCO-OSPF-TRAP-MIB", "cospfShamLinkStateChange"))
)
if mibBuilder.loadTexts:
    ciscoOspfTrapEventGroup.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoOspfTrapEventGroup.setDescription("A grouping of OSPF Trap Events, as specified in NOTIFICATION-TYPE constructs. This has been deprecated by ciscoOspfTrapEventGroupRev1.")

ciscoOspfTrapEventGroupRev1 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 101, 2, 1, 3)
)
ciscoOspfTrapEventGroupRev1.setObjects(
      *(("CISCO-OSPF-TRAP-MIB", "cospfIfConfigError"),
        ("CISCO-OSPF-TRAP-MIB", "cospfVirtIfConfigError"),
        ("CISCO-OSPF-TRAP-MIB", "cospfTxRetransmit"),
        ("CISCO-OSPF-TRAP-MIB", "cospfVirtIfTxRetransmit"),
        ("CISCO-OSPF-TRAP-MIB", "cospfOriginateLsa"),
        ("CISCO-OSPF-TRAP-MIB", "cospfMaxAgeLsa"),
        ("CISCO-OSPF-TRAP-MIB", "cospfNssaTranslatorStatusChange"),
        ("CISCO-OSPF-TRAP-MIB", "cospfShamLinksStateChange"),
        ("CISCO-OSPF-TRAP-MIB", "cospfShamLinkNbrStateChange"),
        ("CISCO-OSPF-TRAP-MIB", "cospfShamLinkConfigError"),
        ("CISCO-OSPF-TRAP-MIB", "cospfShamLinkAuthFailure"),
        ("CISCO-OSPF-TRAP-MIB", "cospfShamLinkRxBadPacket"),
        ("CISCO-OSPF-TRAP-MIB", "cospfShamLinkTxRetransmit"))
)
if mibBuilder.loadTexts:
    ciscoOspfTrapEventGroupRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoOspfTrapEventGroupRev1.setDescription("A grouping of OSPF Trap Events, as specified in NOTIFICATION-TYPE constructs.")


# Agent capabilities


# Module compliance

ciscoOspfTrapMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 101, 2, 2, 1)
)
ciscoOspfTrapMIBCompliance.setObjects(
      *(("CISCO-OSPF-TRAP-MIB", "ciscoOspfTrapEventGroup"),
        ("CISCO-OSPF-TRAP-MIB", "ciscoOspfTrapControlGroup"))
)
if mibBuilder.loadTexts:
    ciscoOspfTrapMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoOspfTrapMIBCompliance.setDescription("The compliance statements for the Cisco OSPF TRAP MIB. These statements are deprecated by ciscoOspfTrapMIBComplianceRev1.")

ciscoOspfTrapMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 101, 2, 2, 2)
)
ciscoOspfTrapMIBComplianceRev1.setObjects(
      *(("CISCO-OSPF-TRAP-MIB", "ciscoOspfTrapEventGroupRev1"),
        ("CISCO-OSPF-TRAP-MIB", "ciscoOspfTrapControlGroup"))
)
if mibBuilder.loadTexts:
    ciscoOspfTrapMIBComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoOspfTrapMIBComplianceRev1.setDescription("The compliance statements for the Cisco OSPF TRAP MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-OSPF-TRAP-MIB",
    **{"ciscoOspfTrapMIB": ciscoOspfTrapMIB,
       "ciscoOspfTrapMIBNotifs": ciscoOspfTrapMIBNotifs,
       "cospfIfConfigError": cospfIfConfigError,
       "cospfVirtIfConfigError": cospfVirtIfConfigError,
       "cospfTxRetransmit": cospfTxRetransmit,
       "cospfVirtIfTxRetransmit": cospfVirtIfTxRetransmit,
       "cospfOriginateLsa": cospfOriginateLsa,
       "cospfMaxAgeLsa": cospfMaxAgeLsa,
       "cospfNssaTranslatorStatusChange": cospfNssaTranslatorStatusChange,
       "cospfShamLinkStateChange": cospfShamLinkStateChange,
       "cospfShamLinkNbrStateChange": cospfShamLinkNbrStateChange,
       "cospfShamLinkConfigError": cospfShamLinkConfigError,
       "cospfShamLinkAuthFailure": cospfShamLinkAuthFailure,
       "cospfShamLinkRxBadPacket": cospfShamLinkRxBadPacket,
       "cospfShamLinkTxRetransmit": cospfShamLinkTxRetransmit,
       "cospfShamLinksStateChange": cospfShamLinksStateChange,
       "ciscoOspfTrapMIBObjects": ciscoOspfTrapMIBObjects,
       "cospfTrapControl": cospfTrapControl,
       "cospfSetTrap": cospfSetTrap,
       "cospfConfigErrorType": cospfConfigErrorType,
       "cospfPacketType": cospfPacketType,
       "cospfPacketSrc": cospfPacketSrc,
       "ciscoOspfTrapMIBConform": ciscoOspfTrapMIBConform,
       "ciscoOspfTrapMIBGroups": ciscoOspfTrapMIBGroups,
       "ciscoOspfTrapEventGroup": ciscoOspfTrapEventGroup,
       "ciscoOspfTrapControlGroup": ciscoOspfTrapControlGroup,
       "ciscoOspfTrapEventGroupRev1": ciscoOspfTrapEventGroupRev1,
       "ciscoOspfTrapMIBCompliances": ciscoOspfTrapMIBCompliances,
       "ciscoOspfTrapMIBCompliance": ciscoOspfTrapMIBCompliance,
       "ciscoOspfTrapMIBComplianceRev1": ciscoOspfTrapMIBComplianceRev1}
)
