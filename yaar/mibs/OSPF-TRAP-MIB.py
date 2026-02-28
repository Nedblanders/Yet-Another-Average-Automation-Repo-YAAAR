# SNMP MIB module (OSPF-TRAP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\OSPF-TRAP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:36:32 2026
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

(ospf,
 ospfAddressLessIf,
 ospfAreaId,
 ospfAreaNssaTranslatorState,
 ospfExtLsdbLimit,
 ospfIfIpAddress,
 ospfIfState,
 ospfLsdbAreaId,
 ospfLsdbLsid,
 ospfLsdbRouterId,
 ospfLsdbType,
 ospfNbrAddressLessIndex,
 ospfNbrIpAddr,
 ospfNbrRestartHelperAge,
 ospfNbrRestartHelperExitReason,
 ospfNbrRestartHelperStatus,
 ospfNbrRtrId,
 ospfNbrState,
 ospfRestartExitReason,
 ospfRestartInterval,
 ospfRestartStatus,
 ospfRouterId,
 ospfVirtIfAreaId,
 ospfVirtIfNeighbor,
 ospfVirtIfState,
 ospfVirtNbrArea,
 ospfVirtNbrRestartHelperAge,
 ospfVirtNbrRestartHelperExitReason,
 ospfVirtNbrRestartHelperStatus,
 ospfVirtNbrRtrId,
 ospfVirtNbrState) = mibBuilder.importSymbols(
    "OSPF-MIB",
    "ospf",
    "ospfAddressLessIf",
    "ospfAreaId",
    "ospfAreaNssaTranslatorState",
    "ospfExtLsdbLimit",
    "ospfIfIpAddress",
    "ospfIfState",
    "ospfLsdbAreaId",
    "ospfLsdbLsid",
    "ospfLsdbRouterId",
    "ospfLsdbType",
    "ospfNbrAddressLessIndex",
    "ospfNbrIpAddr",
    "ospfNbrRestartHelperAge",
    "ospfNbrRestartHelperExitReason",
    "ospfNbrRestartHelperStatus",
    "ospfNbrRtrId",
    "ospfNbrState",
    "ospfRestartExitReason",
    "ospfRestartInterval",
    "ospfRestartStatus",
    "ospfRouterId",
    "ospfVirtIfAreaId",
    "ospfVirtIfNeighbor",
    "ospfVirtIfState",
    "ospfVirtNbrArea",
    "ospfVirtNbrRestartHelperAge",
    "ospfVirtNbrRestartHelperExitReason",
    "ospfVirtNbrRestartHelperStatus",
    "ospfVirtNbrRtrId",
    "ospfVirtNbrState")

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

ospfTrap = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 14, 16)
)
if mibBuilder.loadTexts:
    ospfTrap.setRevisions(
        ("2006-11-10 00:00",
         "1995-01-20 12:25")
    )
if mibBuilder.loadTexts:
    ospfTrap.setLastUpdated("200611100000Z")
if mibBuilder.loadTexts:
    ospfTrap.setOrganization("IETF OSPF Working Group")
if mibBuilder.loadTexts:
    ospfTrap.setContactInfo("WG E-Mail: ospf@ietf.org WG Chairs: acee@cisco.com rohit@gmail.com Editors: Dan Joyal Nortel 600 Technology Park Drive Billerica, MA 01821 djoyal@nortel.com Piotr Galecki Airvana 19 Alpha Road Chelmsford, MA 01824 pgalecki@airvana.com Spencer Giacalone CSFB Eleven Madison Ave New York, NY 10010-3629 spencer.giacalone@gmail.com")
if mibBuilder.loadTexts:
    ospfTrap.setDescription("The MIB module to describe traps for the OSPF Version 2 Protocol. Copyright (C) The IETF Trust (2006). This version of this MIB module is part of RFC 4750; see the RFC itself for full legal notices.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_OspfTrapControl_ObjectIdentity = ObjectIdentity
ospfTrapControl = _OspfTrapControl_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 14, 16, 1)
)


class _OspfSetTrap_Type(OctetString):
    """Custom type ospfSetTrap based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
    )
    fixed_length = 4


_OspfSetTrap_Type.__name__ = "OctetString"
_OspfSetTrap_Object = MibScalar
ospfSetTrap = _OspfSetTrap_Object(
    (1, 3, 6, 1, 2, 1, 14, 16, 1, 1),
    _OspfSetTrap_Type()
)
ospfSetTrap.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ospfSetTrap.setStatus("current")
if mibBuilder.loadTexts:
    ospfSetTrap.setDescription("A 4-octet string serving as a bit map for the trap events defined by the OSPF traps. This object is used to enable and disable specific OSPF traps where a 1 in the bit field represents enabled. The right-most bit (least significant) represents trap 0. This object is persistent and when written the entity SHOULD save the change to non-volatile storage.")


class _OspfConfigErrorType_Type(Integer32):
    """Custom type ospfConfigErrorType based on Integer32"""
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
          ("duplicateRouterId", 12),
          ("noError", 13))
    )


_OspfConfigErrorType_Type.__name__ = "Integer32"
_OspfConfigErrorType_Object = MibScalar
ospfConfigErrorType = _OspfConfigErrorType_Object(
    (1, 3, 6, 1, 2, 1, 14, 16, 1, 2),
    _OspfConfigErrorType_Type()
)
ospfConfigErrorType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfConfigErrorType.setStatus("current")
if mibBuilder.loadTexts:
    ospfConfigErrorType.setDescription("Potential types of configuration conflicts. Used by the ospfConfigError and ospfConfigVirtError traps. When the last value of a trap using this object is needed, but no traps of that type have been sent, this value pertaining to this object should be returned as noError.")


class _OspfPacketType_Type(Integer32):
    """Custom type ospfPacketType based on Integer32"""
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


_OspfPacketType_Type.__name__ = "Integer32"
_OspfPacketType_Object = MibScalar
ospfPacketType = _OspfPacketType_Object(
    (1, 3, 6, 1, 2, 1, 14, 16, 1, 3),
    _OspfPacketType_Type()
)
ospfPacketType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfPacketType.setStatus("current")
if mibBuilder.loadTexts:
    ospfPacketType.setDescription("OSPF packet types. When the last value of a trap using this object is needed, but no traps of that type have been sent, this value pertaining to this object should be returned as nullPacket.")
_OspfPacketSrc_Type = IpAddress
_OspfPacketSrc_Object = MibScalar
ospfPacketSrc = _OspfPacketSrc_Object(
    (1, 3, 6, 1, 2, 1, 14, 16, 1, 4),
    _OspfPacketSrc_Type()
)
ospfPacketSrc.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfPacketSrc.setStatus("current")
if mibBuilder.loadTexts:
    ospfPacketSrc.setDescription("The IP address of an inbound packet that cannot be identified by a neighbor instance. When the last value of a trap using this object is needed, but no traps of that type have been sent, this value pertaining to this object should be returned as 0.0.0.0.")
_OspfTraps_ObjectIdentity = ObjectIdentity
ospfTraps = _OspfTraps_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 14, 16, 2)
)
_OspfTrapConformance_ObjectIdentity = ObjectIdentity
ospfTrapConformance = _OspfTrapConformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 14, 16, 3)
)
_OspfTrapGroups_ObjectIdentity = ObjectIdentity
ospfTrapGroups = _OspfTrapGroups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 14, 16, 3, 1)
)
_OspfTrapCompliances_ObjectIdentity = ObjectIdentity
ospfTrapCompliances = _OspfTrapCompliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 14, 16, 3, 2)
)

# Managed Objects groups

ospfTrapControlGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 14, 16, 3, 1, 1)
)
ospfTrapControlGroup.setObjects(
      *(("OSPF-TRAP-MIB", "ospfSetTrap"),
        ("OSPF-TRAP-MIB", "ospfConfigErrorType"),
        ("OSPF-TRAP-MIB", "ospfPacketType"),
        ("OSPF-TRAP-MIB", "ospfPacketSrc"))
)
if mibBuilder.loadTexts:
    ospfTrapControlGroup.setStatus("current")
if mibBuilder.loadTexts:
    ospfTrapControlGroup.setDescription("These objects are required to control traps from OSPF systems.")


# Notification objects

ospfVirtIfStateChange = NotificationType(
    (1, 3, 6, 1, 2, 1, 14, 16, 2, 1)
)
ospfVirtIfStateChange.setObjects(
      *(("OSPF-MIB", "ospfRouterId"),
        ("OSPF-MIB", "ospfVirtIfAreaId"),
        ("OSPF-MIB", "ospfVirtIfNeighbor"),
        ("OSPF-MIB", "ospfVirtIfState"))
)
if mibBuilder.loadTexts:
    ospfVirtIfStateChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ospfVirtIfStateChange.setDescription("An ospfVirtIfStateChange trap signifies that there has been a change in the state of an OSPF virtual interface. This trap should be generated when the interface state regresses (e.g., goes from Point-to-Point to Down) or progresses to a terminal state (i.e., Point-to-Point).")

ospfNbrStateChange = NotificationType(
    (1, 3, 6, 1, 2, 1, 14, 16, 2, 2)
)
ospfNbrStateChange.setObjects(
      *(("OSPF-MIB", "ospfRouterId"),
        ("OSPF-MIB", "ospfNbrIpAddr"),
        ("OSPF-MIB", "ospfNbrAddressLessIndex"),
        ("OSPF-MIB", "ospfNbrRtrId"),
        ("OSPF-MIB", "ospfNbrState"))
)
if mibBuilder.loadTexts:
    ospfNbrStateChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ospfNbrStateChange.setDescription("An ospfNbrStateChange trap signifies that there has been a change in the state of a non-virtual OSPF neighbor. This trap should be generated when the neighbor state regresses (e.g., goes from Attempt or Full to 1-Way or Down) or progresses to a terminal state (e.g., 2-Way or Full). When an neighbor transitions from or to Full on non-broadcast multi-access and broadcast networks, the trap should be generated by the designated router. A designated router transitioning to Down will be noted by ospfIfStateChange.")

ospfVirtNbrStateChange = NotificationType(
    (1, 3, 6, 1, 2, 1, 14, 16, 2, 3)
)
ospfVirtNbrStateChange.setObjects(
      *(("OSPF-MIB", "ospfRouterId"),
        ("OSPF-MIB", "ospfVirtNbrArea"),
        ("OSPF-MIB", "ospfVirtNbrRtrId"),
        ("OSPF-MIB", "ospfVirtNbrState"))
)
if mibBuilder.loadTexts:
    ospfVirtNbrStateChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ospfVirtNbrStateChange.setDescription("An ospfVirtNbrStateChange trap signifies that there has been a change in the state of an OSPF virtual neighbor. This trap should be generated when the neighbor state regresses (e.g., goes from Attempt or Full to 1-Way or Down) or progresses to a terminal state (e.g., Full).")

ospfIfConfigError = NotificationType(
    (1, 3, 6, 1, 2, 1, 14, 16, 2, 4)
)
ospfIfConfigError.setObjects(
      *(("OSPF-MIB", "ospfRouterId"),
        ("OSPF-MIB", "ospfIfIpAddress"),
        ("OSPF-MIB", "ospfAddressLessIf"),
        ("OSPF-TRAP-MIB", "ospfPacketSrc"),
        ("OSPF-TRAP-MIB", "ospfConfigErrorType"),
        ("OSPF-TRAP-MIB", "ospfPacketType"))
)
if mibBuilder.loadTexts:
    ospfIfConfigError.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ospfIfConfigError.setDescription("An ospfIfConfigError trap signifies that a packet has been received on a non-virtual interface from a router whose configuration parameters conflict with this router's configuration parameters. Note that the event optionMismatch should cause a trap only if it prevents an adjacency from forming.")

ospfVirtIfConfigError = NotificationType(
    (1, 3, 6, 1, 2, 1, 14, 16, 2, 5)
)
ospfVirtIfConfigError.setObjects(
      *(("OSPF-MIB", "ospfRouterId"),
        ("OSPF-MIB", "ospfVirtIfAreaId"),
        ("OSPF-MIB", "ospfVirtIfNeighbor"),
        ("OSPF-TRAP-MIB", "ospfConfigErrorType"),
        ("OSPF-TRAP-MIB", "ospfPacketType"))
)
if mibBuilder.loadTexts:
    ospfVirtIfConfigError.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ospfVirtIfConfigError.setDescription("An ospfVirtIfConfigError trap signifies that a packet has been received on a virtual interface from a router whose configuration parameters conflict with this router's configuration parameters. Note that the event optionMismatch should cause a trap only if it prevents an adjacency from forming.")

ospfIfAuthFailure = NotificationType(
    (1, 3, 6, 1, 2, 1, 14, 16, 2, 6)
)
ospfIfAuthFailure.setObjects(
      *(("OSPF-MIB", "ospfRouterId"),
        ("OSPF-MIB", "ospfIfIpAddress"),
        ("OSPF-MIB", "ospfAddressLessIf"),
        ("OSPF-TRAP-MIB", "ospfPacketSrc"),
        ("OSPF-TRAP-MIB", "ospfConfigErrorType"),
        ("OSPF-TRAP-MIB", "ospfPacketType"))
)
if mibBuilder.loadTexts:
    ospfIfAuthFailure.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ospfIfAuthFailure.setDescription("An ospfIfAuthFailure trap signifies that a packet has been received on a non-virtual interface from a router whose authentication key or authentication type conflicts with this router's authentication key or authentication type.")

ospfVirtIfAuthFailure = NotificationType(
    (1, 3, 6, 1, 2, 1, 14, 16, 2, 7)
)
ospfVirtIfAuthFailure.setObjects(
      *(("OSPF-MIB", "ospfRouterId"),
        ("OSPF-MIB", "ospfVirtIfAreaId"),
        ("OSPF-MIB", "ospfVirtIfNeighbor"),
        ("OSPF-TRAP-MIB", "ospfConfigErrorType"),
        ("OSPF-TRAP-MIB", "ospfPacketType"))
)
if mibBuilder.loadTexts:
    ospfVirtIfAuthFailure.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ospfVirtIfAuthFailure.setDescription("An ospfVirtIfAuthFailure trap signifies that a packet has been received on a virtual interface from a router whose authentication key or authentication type conflicts with this router's authentication key or authentication type.")

ospfIfRxBadPacket = NotificationType(
    (1, 3, 6, 1, 2, 1, 14, 16, 2, 8)
)
ospfIfRxBadPacket.setObjects(
      *(("OSPF-MIB", "ospfRouterId"),
        ("OSPF-MIB", "ospfIfIpAddress"),
        ("OSPF-MIB", "ospfAddressLessIf"),
        ("OSPF-TRAP-MIB", "ospfPacketSrc"),
        ("OSPF-TRAP-MIB", "ospfPacketType"))
)
if mibBuilder.loadTexts:
    ospfIfRxBadPacket.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ospfIfRxBadPacket.setDescription("An ospfIfRxBadPacket trap signifies that an OSPF packet has been received on a non-virtual interface that cannot be parsed.")

ospfVirtIfRxBadPacket = NotificationType(
    (1, 3, 6, 1, 2, 1, 14, 16, 2, 9)
)
ospfVirtIfRxBadPacket.setObjects(
      *(("OSPF-MIB", "ospfRouterId"),
        ("OSPF-MIB", "ospfVirtIfAreaId"),
        ("OSPF-MIB", "ospfVirtIfNeighbor"),
        ("OSPF-TRAP-MIB", "ospfPacketType"))
)
if mibBuilder.loadTexts:
    ospfVirtIfRxBadPacket.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ospfVirtIfRxBadPacket.setDescription("An ospfVirtIfRxBadPacket trap signifies that an OSPF packet has been received on a virtual interface that cannot be parsed.")

ospfTxRetransmit = NotificationType(
    (1, 3, 6, 1, 2, 1, 14, 16, 2, 10)
)
ospfTxRetransmit.setObjects(
      *(("OSPF-MIB", "ospfRouterId"),
        ("OSPF-MIB", "ospfIfIpAddress"),
        ("OSPF-MIB", "ospfAddressLessIf"),
        ("OSPF-MIB", "ospfNbrRtrId"),
        ("OSPF-TRAP-MIB", "ospfPacketType"),
        ("OSPF-MIB", "ospfLsdbType"),
        ("OSPF-MIB", "ospfLsdbLsid"),
        ("OSPF-MIB", "ospfLsdbRouterId"))
)
if mibBuilder.loadTexts:
    ospfTxRetransmit.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ospfTxRetransmit.setDescription("An ospfTxRetransmit trap signifies than an OSPF packet has been retransmitted on a non-virtual interface. All packets that may be retransmitted are associated with an LSDB entry. The LS type, LS ID, and Router ID are used to identify the LSDB entry.")

ospfVirtIfTxRetransmit = NotificationType(
    (1, 3, 6, 1, 2, 1, 14, 16, 2, 11)
)
ospfVirtIfTxRetransmit.setObjects(
      *(("OSPF-MIB", "ospfRouterId"),
        ("OSPF-MIB", "ospfVirtIfAreaId"),
        ("OSPF-MIB", "ospfVirtIfNeighbor"),
        ("OSPF-TRAP-MIB", "ospfPacketType"),
        ("OSPF-MIB", "ospfLsdbType"),
        ("OSPF-MIB", "ospfLsdbLsid"),
        ("OSPF-MIB", "ospfLsdbRouterId"))
)
if mibBuilder.loadTexts:
    ospfVirtIfTxRetransmit.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ospfVirtIfTxRetransmit.setDescription("An ospfVirtIfTxRetransmit trap signifies than an OSPF packet has been retransmitted on a virtual interface. All packets that may be retransmitted are associated with an LSDB entry. The LS type, LS ID, and Router ID are used to identify the LSDB entry.")

ospfOriginateLsa = NotificationType(
    (1, 3, 6, 1, 2, 1, 14, 16, 2, 12)
)
ospfOriginateLsa.setObjects(
      *(("OSPF-MIB", "ospfRouterId"),
        ("OSPF-MIB", "ospfLsdbAreaId"),
        ("OSPF-MIB", "ospfLsdbType"),
        ("OSPF-MIB", "ospfLsdbLsid"),
        ("OSPF-MIB", "ospfLsdbRouterId"))
)
if mibBuilder.loadTexts:
    ospfOriginateLsa.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ospfOriginateLsa.setDescription("An ospfOriginateLsa trap signifies that a new LSA has been originated by this router. This trap should not be invoked for simple refreshes of LSAs (which happens every 30 minutes), but instead will only be invoked when an LSA is (re)originated due to a topology change. Additionally, this trap does not include LSAs that are being flushed because they have reached MaxAge.")

ospfMaxAgeLsa = NotificationType(
    (1, 3, 6, 1, 2, 1, 14, 16, 2, 13)
)
ospfMaxAgeLsa.setObjects(
      *(("OSPF-MIB", "ospfRouterId"),
        ("OSPF-MIB", "ospfLsdbAreaId"),
        ("OSPF-MIB", "ospfLsdbType"),
        ("OSPF-MIB", "ospfLsdbLsid"),
        ("OSPF-MIB", "ospfLsdbRouterId"))
)
if mibBuilder.loadTexts:
    ospfMaxAgeLsa.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ospfMaxAgeLsa.setDescription("An ospfMaxAgeLsa trap signifies that one of the LSAs in the router's link state database has aged to MaxAge.")

ospfLsdbOverflow = NotificationType(
    (1, 3, 6, 1, 2, 1, 14, 16, 2, 14)
)
ospfLsdbOverflow.setObjects(
      *(("OSPF-MIB", "ospfRouterId"),
        ("OSPF-MIB", "ospfExtLsdbLimit"))
)
if mibBuilder.loadTexts:
    ospfLsdbOverflow.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ospfLsdbOverflow.setDescription("An ospfLsdbOverflow trap signifies that the number of LSAs in the router's link state database has exceeded ospfExtLsdbLimit.")

ospfLsdbApproachingOverflow = NotificationType(
    (1, 3, 6, 1, 2, 1, 14, 16, 2, 15)
)
ospfLsdbApproachingOverflow.setObjects(
      *(("OSPF-MIB", "ospfRouterId"),
        ("OSPF-MIB", "ospfExtLsdbLimit"))
)
if mibBuilder.loadTexts:
    ospfLsdbApproachingOverflow.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ospfLsdbApproachingOverflow.setDescription("An ospfLsdbApproachingOverflow trap signifies that the number of LSAs in the router's link state database has exceeded ninety percent of ospfExtLsdbLimit.")

ospfIfStateChange = NotificationType(
    (1, 3, 6, 1, 2, 1, 14, 16, 2, 16)
)
ospfIfStateChange.setObjects(
      *(("OSPF-MIB", "ospfRouterId"),
        ("OSPF-MIB", "ospfIfIpAddress"),
        ("OSPF-MIB", "ospfAddressLessIf"),
        ("OSPF-MIB", "ospfIfState"))
)
if mibBuilder.loadTexts:
    ospfIfStateChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ospfIfStateChange.setDescription("An ospfIfStateChange trap signifies that there has been a change in the state of a non-virtual OSPF interface. This trap should be generated when the interface state regresses (e.g., goes from Dr to Down) or progresses to a terminal state (i.e., Point-to-Point, DR Other, Dr, or Backup).")

ospfNssaTranslatorStatusChange = NotificationType(
    (1, 3, 6, 1, 2, 1, 14, 16, 2, 17)
)
ospfNssaTranslatorStatusChange.setObjects(
      *(("OSPF-MIB", "ospfRouterId"),
        ("OSPF-MIB", "ospfAreaId"),
        ("OSPF-MIB", "ospfAreaNssaTranslatorState"))
)
if mibBuilder.loadTexts:
    ospfNssaTranslatorStatusChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ospfNssaTranslatorStatusChange.setDescription("An ospfNssaTranslatorStatusChange trap indicates that there has been a change in the router's ability to translate OSPF type-7 LSAs into OSPF type-5 LSAs. This trap should be generated when the translator status transitions from or to any defined status on a per-area basis.")

ospfRestartStatusChange = NotificationType(
    (1, 3, 6, 1, 2, 1, 14, 16, 2, 18)
)
ospfRestartStatusChange.setObjects(
      *(("OSPF-MIB", "ospfRouterId"),
        ("OSPF-MIB", "ospfRestartStatus"),
        ("OSPF-MIB", "ospfRestartInterval"),
        ("OSPF-MIB", "ospfRestartExitReason"))
)
if mibBuilder.loadTexts:
    ospfRestartStatusChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ospfRestartStatusChange.setDescription("An ospfRestartStatusChange trap signifies that there has been a change in the graceful restart state for the router. This trap should be generated when the router restart status changes.")

ospfNbrRestartHelperStatusChange = NotificationType(
    (1, 3, 6, 1, 2, 1, 14, 16, 2, 19)
)
ospfNbrRestartHelperStatusChange.setObjects(
      *(("OSPF-MIB", "ospfRouterId"),
        ("OSPF-MIB", "ospfNbrIpAddr"),
        ("OSPF-MIB", "ospfNbrAddressLessIndex"),
        ("OSPF-MIB", "ospfNbrRtrId"),
        ("OSPF-MIB", "ospfNbrRestartHelperStatus"),
        ("OSPF-MIB", "ospfNbrRestartHelperAge"),
        ("OSPF-MIB", "ospfNbrRestartHelperExitReason"))
)
if mibBuilder.loadTexts:
    ospfNbrRestartHelperStatusChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ospfNbrRestartHelperStatusChange.setDescription("An ospfNbrRestartHelperStatusChange trap signifies that there has been a change in the graceful restart helper state for the neighbor. This trap should be generated when the neighbor restart helper status transitions for a neighbor.")

ospfVirtNbrRestartHelperStatusChange = NotificationType(
    (1, 3, 6, 1, 2, 1, 14, 16, 2, 20)
)
ospfVirtNbrRestartHelperStatusChange.setObjects(
      *(("OSPF-MIB", "ospfRouterId"),
        ("OSPF-MIB", "ospfVirtNbrArea"),
        ("OSPF-MIB", "ospfVirtNbrRtrId"),
        ("OSPF-MIB", "ospfVirtNbrRestartHelperStatus"),
        ("OSPF-MIB", "ospfVirtNbrRestartHelperAge"),
        ("OSPF-MIB", "ospfVirtNbrRestartHelperExitReason"))
)
if mibBuilder.loadTexts:
    ospfVirtNbrRestartHelperStatusChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ospfVirtNbrRestartHelperStatusChange.setDescription("An ospfVirtNbrRestartHelperStatusChange trap signifies that there has been a change in the graceful restart helper state for the virtual neighbor. This trap should be generated when the virtual neighbor restart helper status transitions for a virtual neighbor.")


# Notifications groups

ospfTrapEventGroup = NotificationGroup(
    (1, 3, 6, 1, 2, 1, 14, 16, 3, 1, 2)
)
ospfTrapEventGroup.setObjects(
      *(("OSPF-TRAP-MIB", "ospfVirtIfStateChange"),
        ("OSPF-TRAP-MIB", "ospfNbrStateChange"),
        ("OSPF-TRAP-MIB", "ospfVirtNbrStateChange"),
        ("OSPF-TRAP-MIB", "ospfIfConfigError"),
        ("OSPF-TRAP-MIB", "ospfVirtIfConfigError"),
        ("OSPF-TRAP-MIB", "ospfIfAuthFailure"),
        ("OSPF-TRAP-MIB", "ospfVirtIfAuthFailure"),
        ("OSPF-TRAP-MIB", "ospfIfRxBadPacket"),
        ("OSPF-TRAP-MIB", "ospfVirtIfRxBadPacket"),
        ("OSPF-TRAP-MIB", "ospfTxRetransmit"),
        ("OSPF-TRAP-MIB", "ospfVirtIfTxRetransmit"),
        ("OSPF-TRAP-MIB", "ospfOriginateLsa"),
        ("OSPF-TRAP-MIB", "ospfMaxAgeLsa"),
        ("OSPF-TRAP-MIB", "ospfLsdbOverflow"),
        ("OSPF-TRAP-MIB", "ospfLsdbApproachingOverflow"),
        ("OSPF-TRAP-MIB", "ospfIfStateChange"),
        ("OSPF-TRAP-MIB", "ospfNssaTranslatorStatusChange"),
        ("OSPF-TRAP-MIB", "ospfRestartStatusChange"),
        ("OSPF-TRAP-MIB", "ospfNbrRestartHelperStatusChange"),
        ("OSPF-TRAP-MIB", "ospfVirtNbrRestartHelperStatusChange"))
)
if mibBuilder.loadTexts:
    ospfTrapEventGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ospfTrapEventGroup.setDescription("A grouping of OSPF trap events, as specified in NOTIFICATION-TYPE constructs.")


# Agent capabilities


# Module compliance

ospfTrapCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 14, 16, 3, 2, 1)
)
ospfTrapCompliance.setObjects(
    ("OSPF-TRAP-MIB", "ospfTrapControlGroup")
)
if mibBuilder.loadTexts:
    ospfTrapCompliance.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ospfTrapCompliance.setDescription("The compliance statement.")

ospfTrapCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 14, 16, 3, 2, 2)
)
ospfTrapCompliance2.setObjects(
      *(("OSPF-TRAP-MIB", "ospfTrapControlGroup"),
        ("OSPF-TRAP-MIB", "ospfTrapEventGroup"))
)
if mibBuilder.loadTexts:
    ospfTrapCompliance2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ospfTrapCompliance2.setDescription("The compliance statement.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "OSPF-TRAP-MIB",
    **{"ospfTrap": ospfTrap,
       "ospfTrapControl": ospfTrapControl,
       "ospfSetTrap": ospfSetTrap,
       "ospfConfigErrorType": ospfConfigErrorType,
       "ospfPacketType": ospfPacketType,
       "ospfPacketSrc": ospfPacketSrc,
       "ospfTraps": ospfTraps,
       "ospfVirtIfStateChange": ospfVirtIfStateChange,
       "ospfNbrStateChange": ospfNbrStateChange,
       "ospfVirtNbrStateChange": ospfVirtNbrStateChange,
       "ospfIfConfigError": ospfIfConfigError,
       "ospfVirtIfConfigError": ospfVirtIfConfigError,
       "ospfIfAuthFailure": ospfIfAuthFailure,
       "ospfVirtIfAuthFailure": ospfVirtIfAuthFailure,
       "ospfIfRxBadPacket": ospfIfRxBadPacket,
       "ospfVirtIfRxBadPacket": ospfVirtIfRxBadPacket,
       "ospfTxRetransmit": ospfTxRetransmit,
       "ospfVirtIfTxRetransmit": ospfVirtIfTxRetransmit,
       "ospfOriginateLsa": ospfOriginateLsa,
       "ospfMaxAgeLsa": ospfMaxAgeLsa,
       "ospfLsdbOverflow": ospfLsdbOverflow,
       "ospfLsdbApproachingOverflow": ospfLsdbApproachingOverflow,
       "ospfIfStateChange": ospfIfStateChange,
       "ospfNssaTranslatorStatusChange": ospfNssaTranslatorStatusChange,
       "ospfRestartStatusChange": ospfRestartStatusChange,
       "ospfNbrRestartHelperStatusChange": ospfNbrRestartHelperStatusChange,
       "ospfVirtNbrRestartHelperStatusChange": ospfVirtNbrRestartHelperStatusChange,
       "ospfTrapConformance": ospfTrapConformance,
       "ospfTrapGroups": ospfTrapGroups,
       "ospfTrapControlGroup": ospfTrapControlGroup,
       "ospfTrapEventGroup": ospfTrapEventGroup,
       "ospfTrapCompliances": ospfTrapCompliances,
       "ospfTrapCompliance": ospfTrapCompliance,
       "ospfTrapCompliance2": ospfTrapCompliance2}
)
