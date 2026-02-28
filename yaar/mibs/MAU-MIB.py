# SNMP MIB module (MAU-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\MAU-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:49:11 2026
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

(IANAifJackType,
 IANAifMauAutoNegCapBits,
 IANAifMauMediaAvailable,
 IANAifMauTypeListBits) = mibBuilder.importSymbols(
    "IANA-MAU-MIB",
    "IANAifJackType",
    "IANAifMauAutoNegCapBits",
    "IANAifMauMediaAvailable",
    "IANAifMauTypeListBits")

(InterfaceIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex")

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
 iso,
 mib_2) = mibBuilder.importSymbols(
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
    "iso",
    "mib-2")

(AutonomousType,
 DisplayString,
 PhysAddress,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "AutonomousType",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

mauMod = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 26, 6)
)
if mibBuilder.loadTexts:
    mauMod.setRevisions(
        ("2007-04-21 00:00",
         "2003-09-19 00:00",
         "1999-08-24 04:00",
         "1997-10-31 00:00",
         "1993-09-30 00:00")
    )
if mibBuilder.loadTexts:
    mauMod.setLastUpdated("200704210000Z")
if mibBuilder.loadTexts:
    mauMod.setOrganization("IETF Ethernet Interfaces and Hub MIB Working Group")
if mibBuilder.loadTexts:
    mauMod.setContactInfo("WG charter: http://www.ietf.org/html.charters/hubmib-charter.html Mailing Lists: General Discussion: hubmib@ietf.org To Subscribe: hubmib-request@ietf.org In Body: subscribe your_email_address Chair: Bert Wijnen Postal: Alcatel-Lucent Schagen 33 3461 GL Linschoten Netherlands Phone: +31-348-407-775 EMail: bwijnen@alcatel-lucent.com Editor: Edward Beili Postal: Actelis Networks Inc. 25 Bazel St., P.O.B. 10173 Petach-Tikva 10173 Israel Tel: +972-3-924-3491 EMail: edward.beili@actelis.com")
if mibBuilder.loadTexts:
    mauMod.setDescription("Management information for 802.3 MAUs. The following reference is used throughout this MIB module: [IEEE802.3] refers to: IEEE Std 802.3, 2005 Edition: 'IEEE Standard for Information technology - Telecommunications and information exchange between systems - Local and metropolitan area networks - Specific requirements - Part 3: Carrier sense multiple access with collision detection (CSMA/CD) access method and physical layer specifications'. Of particular interest is Clause 30, 'Management'. Copyright (C) The IETF Trust (2007). This version of this MIB module is part of RFC 4836; see the RFC itself for full legal notices.")


# Types definitions


# TEXTUAL-CONVENTIONS



class JackType(TextualConvention, Integer32):
    status = "deprecated"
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
              14)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("rj45", 2),
          ("rj45S", 3),
          ("db9", 4),
          ("bnc", 5),
          ("fAUI", 6),
          ("mAUI", 7),
          ("fiberSC", 8),
          ("fiberMIC", 9),
          ("fiberST", 10),
          ("telco", 11),
          ("mtrj", 12),
          ("hssdc", 13),
          ("fiberLC", 14))
    )

    if mibBuilder.loadTexts:
        description = "********* THIS TC IS DEPRECATED ********** This TC has been deprecated in favour of IANAifJackType. Common enumeration values for repeater and interface MAU jack types."


# MIB Managed Objects in the order of their OIDs

_SnmpDot3MauMgt_ObjectIdentity = ObjectIdentity
snmpDot3MauMgt = _SnmpDot3MauMgt_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26)
)
_SnmpDot3MauTraps_ObjectIdentity = ObjectIdentity
snmpDot3MauTraps = _SnmpDot3MauTraps_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 0)
)
_Dot3RpMauBasicGroup_ObjectIdentity = ObjectIdentity
dot3RpMauBasicGroup = _Dot3RpMauBasicGroup_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 1)
)
_RpMauTable_Object = MibTable
rpMauTable = _RpMauTable_Object(
    (1, 3, 6, 1, 2, 1, 26, 1, 1)
)
if mibBuilder.loadTexts:
    rpMauTable.setStatus("current")
if mibBuilder.loadTexts:
    rpMauTable.setDescription("Table of descriptive and status information about the MAU(s) attached to the ports of a repeater.")
_RpMauEntry_Object = MibTableRow
rpMauEntry = _RpMauEntry_Object(
    (1, 3, 6, 1, 2, 1, 26, 1, 1, 1)
)
rpMauEntry.setIndexNames(
    (0, "MAU-MIB", "rpMauGroupIndex"),
    (0, "MAU-MIB", "rpMauPortIndex"),
    (0, "MAU-MIB", "rpMauIndex"),
)
if mibBuilder.loadTexts:
    rpMauEntry.setStatus("current")
if mibBuilder.loadTexts:
    rpMauEntry.setDescription("An entry in the table, containing information about a single MAU.")


class _RpMauGroupIndex_Type(Integer32):
    """Custom type rpMauGroupIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_RpMauGroupIndex_Type.__name__ = "Integer32"
_RpMauGroupIndex_Object = MibTableColumn
rpMauGroupIndex = _RpMauGroupIndex_Object(
    (1, 3, 6, 1, 2, 1, 26, 1, 1, 1, 1),
    _RpMauGroupIndex_Type()
)
rpMauGroupIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpMauGroupIndex.setStatus("current")
if mibBuilder.loadTexts:
    rpMauGroupIndex.setReference("RFC 2108, rptrGroupIndex.")
if mibBuilder.loadTexts:
    rpMauGroupIndex.setDescription("This variable uniquely identifies the group containing the port to which the MAU described by this entry is connected. Note: In practice, a group will generally be a field-replaceable unit (i.e., module, card, or board) that can fit in the physical system enclosure, and the group number will correspond to a number marked on the physical enclosure. The group denoted by a particular value of this object is the same as the group denoted by the same value of rptrGroupIndex.")


class _RpMauPortIndex_Type(Integer32):
    """Custom type rpMauPortIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_RpMauPortIndex_Type.__name__ = "Integer32"
_RpMauPortIndex_Object = MibTableColumn
rpMauPortIndex = _RpMauPortIndex_Object(
    (1, 3, 6, 1, 2, 1, 26, 1, 1, 1, 2),
    _RpMauPortIndex_Type()
)
rpMauPortIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpMauPortIndex.setStatus("current")
if mibBuilder.loadTexts:
    rpMauPortIndex.setReference("RFC 2108, rptrPortIndex.")
if mibBuilder.loadTexts:
    rpMauPortIndex.setDescription("This variable uniquely identifies the repeater port within group rpMauGroupIndex to which the MAU described by this entry is connected.")


class _RpMauIndex_Type(Integer32):
    """Custom type rpMauIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_RpMauIndex_Type.__name__ = "Integer32"
_RpMauIndex_Object = MibTableColumn
rpMauIndex = _RpMauIndex_Object(
    (1, 3, 6, 1, 2, 1, 26, 1, 1, 1, 3),
    _RpMauIndex_Type()
)
rpMauIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpMauIndex.setStatus("current")
if mibBuilder.loadTexts:
    rpMauIndex.setReference("[IEEE802.3], 30.5.1.1.1, aMAUID.")
if mibBuilder.loadTexts:
    rpMauIndex.setDescription("This variable uniquely identifies the MAU described by this entry from among other MAUs connected to the same port (rpMauPortIndex).")
_RpMauType_Type = AutonomousType
_RpMauType_Object = MibTableColumn
rpMauType = _RpMauType_Object(
    (1, 3, 6, 1, 2, 1, 26, 1, 1, 1, 4),
    _RpMauType_Type()
)
rpMauType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpMauType.setStatus("current")
if mibBuilder.loadTexts:
    rpMauType.setReference("[IEEE802.3], 30.5.1.1.2, aMAUType.")
if mibBuilder.loadTexts:
    rpMauType.setDescription("This object identifies the MAU type. Values for standard IEEE 802.3 MAU types are defined in the IANA maintained IANA-MAU-MIB module, as OBJECT-IDENTITIES of dot3MauType. If the MAU type is unknown, the object identifier zeroDotZero is returned.")


class _RpMauStatus_Type(Integer32):
    """Custom type rpMauStatus based on Integer32"""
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
        *(("other", 1),
          ("unknown", 2),
          ("operational", 3),
          ("standby", 4),
          ("shutdown", 5),
          ("reset", 6))
    )


_RpMauStatus_Type.__name__ = "Integer32"
_RpMauStatus_Object = MibTableColumn
rpMauStatus = _RpMauStatus_Object(
    (1, 3, 6, 1, 2, 1, 26, 1, 1, 1, 5),
    _RpMauStatus_Type()
)
rpMauStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    rpMauStatus.setStatus("current")
if mibBuilder.loadTexts:
    rpMauStatus.setReference("[IEEE802.3], 30.5.1.1.7, aMAUAdminState, 30.5.1.2.2, acMAUAdminControl, and 30.5.1.2.1, acResetMAU.")
if mibBuilder.loadTexts:
    rpMauStatus.setDescription("The current state of the MAU. This object MAY be implemented as a read-only object by those agents and MAUs that do not implement software control of the MAU state. Some agents may not support setting the value of this object to some of the enumerated values. The value other(1) is returned if the MAU is in a state other than one of the states 2 through 6. The value unknown(2) is returned when the MAU's true state is unknown; for example, when it is being initialized. A MAU in the operational(3) state is fully functional; it operates, and passes signals to its attached DTE or repeater port in accordance to its specification. A MAU in standby(4) state forces DI and CI to idle, and the media transmitter to idle or fault, if supported. Standby(4) mode only applies to link type MAUs. The state of rpMauMediaAvailable is unaffected. A MAU in shutdown(5) state assumes the same condition on DI, CI, and the media transmitter, as though it were powered down or not connected. The MAU MAY return other(1) value for the rpMauJabberState and rpMauMediaAvailable objects when it is in this state. For an AUI, this state will remove power from the AUI. Setting this variable to the value reset(6) resets the MAU in the same manner as a power-off, power-on cycle of at least one-half second would. The agent is not required to return the value reset(6). Setting this variable to the value operational(3), standby(4), or shutdown(5) causes the MAU to assume the respective state, except that setting a mixing-type MAU or an AUI to standby(4) will cause the MAU to enter the shutdown state.")
_RpMauMediaAvailable_Type = IANAifMauMediaAvailable
_RpMauMediaAvailable_Object = MibTableColumn
rpMauMediaAvailable = _RpMauMediaAvailable_Object(
    (1, 3, 6, 1, 2, 1, 26, 1, 1, 1, 6),
    _RpMauMediaAvailable_Type()
)
rpMauMediaAvailable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpMauMediaAvailable.setStatus("current")
if mibBuilder.loadTexts:
    rpMauMediaAvailable.setReference("[IEEE802.3], 30.5.1.1.4, aMediaAvailable.")
if mibBuilder.loadTexts:
    rpMauMediaAvailable.setDescription("This object identifies Media Available state of the MAU, complementary to the rpMauStatus. Values for the standard IEEE 802.3 Media Available states are defined in the IANA maintained IANA-MAU-MIB module, as IANAifMauMediaAvailable TC.")
_RpMauMediaAvailableStateExits_Type = Counter32
_RpMauMediaAvailableStateExits_Object = MibTableColumn
rpMauMediaAvailableStateExits = _RpMauMediaAvailableStateExits_Object(
    (1, 3, 6, 1, 2, 1, 26, 1, 1, 1, 7),
    _RpMauMediaAvailableStateExits_Type()
)
rpMauMediaAvailableStateExits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpMauMediaAvailableStateExits.setStatus("current")
if mibBuilder.loadTexts:
    rpMauMediaAvailableStateExits.setReference("[IEEE802.3], 30.5.1.1.5, aLoseMediaCounter. RFC 2108, rptrMonitorPortLastChange")
if mibBuilder.loadTexts:
    rpMauMediaAvailableStateExits.setDescription("A count of the number of times that rpMauMediaAvailable for this MAU instance leaves the state available(3). Discontinuities in the value of this counter can occur at re-initialization of the management system and at other times, as indicated by the value of rptrMonitorPortLastChange.")


class _RpMauJabberState_Type(Integer32):
    """Custom type rpMauJabberState based on Integer32"""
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
        *(("other", 1),
          ("unknown", 2),
          ("noJabber", 3),
          ("jabbering", 4))
    )


_RpMauJabberState_Type.__name__ = "Integer32"
_RpMauJabberState_Object = MibTableColumn
rpMauJabberState = _RpMauJabberState_Object(
    (1, 3, 6, 1, 2, 1, 26, 1, 1, 1, 8),
    _RpMauJabberState_Type()
)
rpMauJabberState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpMauJabberState.setStatus("current")
if mibBuilder.loadTexts:
    rpMauJabberState.setReference("[IEEE802.3], 30.5.1.1.6, aJabber.jabberFlag.")
if mibBuilder.loadTexts:
    rpMauJabberState.setDescription("The value other(1) is returned if the jabber state is not 2, 3, or 4. The agent MUST always return other(1) for MAU type dot3MauTypeAUI. The value unknown(2) is returned when the MAU's true state is unknown; for example, when it is being initialized. If the MAU is not jabbering the agent returns noJabber(3). This is the 'normal' state. If the MAU is in jabber state the agent returns the jabbering(4) value.")
_RpMauJabberingStateEnters_Type = Counter32
_RpMauJabberingStateEnters_Object = MibTableColumn
rpMauJabberingStateEnters = _RpMauJabberingStateEnters_Object(
    (1, 3, 6, 1, 2, 1, 26, 1, 1, 1, 9),
    _RpMauJabberingStateEnters_Type()
)
rpMauJabberingStateEnters.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpMauJabberingStateEnters.setStatus("current")
if mibBuilder.loadTexts:
    rpMauJabberingStateEnters.setReference("[IEEE802.3], 30.5.1.1.6, aJabber.jabberCounter. RFC 2108, rptrMonitorPortLastChange")
if mibBuilder.loadTexts:
    rpMauJabberingStateEnters.setDescription("A count of the number of times that mauJabberState for this MAU instance enters the state jabbering(4). For MAUs of type dot3MauTypeAUI, dot3MauType100BaseT4, dot3MauType100BaseTX, dot3MauType100BaseFX, and all 1000Mbps types, this counter will always indicate zero. Discontinuities in the value of this counter can occur at re-initialization of the management system and at other times, as indicated by the value of rptrMonitorPortLastChange.")
_RpMauFalseCarriers_Type = Counter32
_RpMauFalseCarriers_Object = MibTableColumn
rpMauFalseCarriers = _RpMauFalseCarriers_Object(
    (1, 3, 6, 1, 2, 1, 26, 1, 1, 1, 10),
    _RpMauFalseCarriers_Type()
)
rpMauFalseCarriers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpMauFalseCarriers.setStatus("current")
if mibBuilder.loadTexts:
    rpMauFalseCarriers.setReference("[IEEE802.3], 30.5.1.1.10, aFalseCarriers. RFC 2108, rptrMonitorPortLastChange")
if mibBuilder.loadTexts:
    rpMauFalseCarriers.setDescription("A count of the number of false carrier events during IDLE in 100BASE-X links. This counter does not increment at the symbol rate. It can increment after a valid carrier completion at a maximum rate of once per 100 ms until the next carrier event. This counter increments only for MAUs of type dot3MauType100BaseT4, dot3MauType100BaseTX, dot3MauType100BaseFX, and all 1000Mbps types. For all other MAU types, this counter will always indicate zero. The approximate minimum time for rollover of this counter is 7.4 hours. Discontinuities in the value of this counter can occur at re-initialization of the management system and at other times, as indicated by the value of rptrMonitorPortLastChange.")
_RpJackTable_Object = MibTable
rpJackTable = _RpJackTable_Object(
    (1, 3, 6, 1, 2, 1, 26, 1, 2)
)
if mibBuilder.loadTexts:
    rpJackTable.setStatus("current")
if mibBuilder.loadTexts:
    rpJackTable.setDescription("Information about the external jacks attached to MAUs attached to the ports of a repeater.")
_RpJackEntry_Object = MibTableRow
rpJackEntry = _RpJackEntry_Object(
    (1, 3, 6, 1, 2, 1, 26, 1, 2, 1)
)
rpJackEntry.setIndexNames(
    (0, "MAU-MIB", "rpMauGroupIndex"),
    (0, "MAU-MIB", "rpMauPortIndex"),
    (0, "MAU-MIB", "rpMauIndex"),
    (0, "MAU-MIB", "rpJackIndex"),
)
if mibBuilder.loadTexts:
    rpJackEntry.setStatus("current")
if mibBuilder.loadTexts:
    rpJackEntry.setDescription("An entry in the table, containing information about a particular jack.")


class _RpJackIndex_Type(Integer32):
    """Custom type rpJackIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_RpJackIndex_Type.__name__ = "Integer32"
_RpJackIndex_Object = MibTableColumn
rpJackIndex = _RpJackIndex_Object(
    (1, 3, 6, 1, 2, 1, 26, 1, 2, 1, 1),
    _RpJackIndex_Type()
)
rpJackIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    rpJackIndex.setStatus("current")
if mibBuilder.loadTexts:
    rpJackIndex.setDescription("This variable uniquely identifies the jack described by this entry from among other jacks attached to the same MAU (rpMauIndex).")
_RpJackType_Type = IANAifJackType
_RpJackType_Object = MibTableColumn
rpJackType = _RpJackType_Object(
    (1, 3, 6, 1, 2, 1, 26, 1, 2, 1, 2),
    _RpJackType_Type()
)
rpJackType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpJackType.setStatus("current")
if mibBuilder.loadTexts:
    rpJackType.setDescription("The jack connector type, as it appears on the outside of the system.")
_Dot3IfMauBasicGroup_ObjectIdentity = ObjectIdentity
dot3IfMauBasicGroup = _Dot3IfMauBasicGroup_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 2)
)
_IfMauTable_Object = MibTable
ifMauTable = _IfMauTable_Object(
    (1, 3, 6, 1, 2, 1, 26, 2, 1)
)
if mibBuilder.loadTexts:
    ifMauTable.setStatus("current")
if mibBuilder.loadTexts:
    ifMauTable.setDescription("Table of descriptive and status information about MAU(s) attached to an interface.")
_IfMauEntry_Object = MibTableRow
ifMauEntry = _IfMauEntry_Object(
    (1, 3, 6, 1, 2, 1, 26, 2, 1, 1)
)
ifMauEntry.setIndexNames(
    (0, "MAU-MIB", "ifMauIfIndex"),
    (0, "MAU-MIB", "ifMauIndex"),
)
if mibBuilder.loadTexts:
    ifMauEntry.setStatus("current")
if mibBuilder.loadTexts:
    ifMauEntry.setDescription("An entry in the table, containing information about a single MAU.")
_IfMauIfIndex_Type = InterfaceIndex
_IfMauIfIndex_Object = MibTableColumn
ifMauIfIndex = _IfMauIfIndex_Object(
    (1, 3, 6, 1, 2, 1, 26, 2, 1, 1, 1),
    _IfMauIfIndex_Type()
)
ifMauIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ifMauIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    ifMauIfIndex.setReference("RFC 2863, ifIndex")
if mibBuilder.loadTexts:
    ifMauIfIndex.setDescription("This variable uniquely identifies the interface to which the MAU described by this entry is connected.")


class _IfMauIndex_Type(Integer32):
    """Custom type ifMauIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_IfMauIndex_Type.__name__ = "Integer32"
_IfMauIndex_Object = MibTableColumn
ifMauIndex = _IfMauIndex_Object(
    (1, 3, 6, 1, 2, 1, 26, 2, 1, 1, 2),
    _IfMauIndex_Type()
)
ifMauIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ifMauIndex.setStatus("current")
if mibBuilder.loadTexts:
    ifMauIndex.setReference("[IEEE802.3], 30.5.1.1.1, aMAUID.")
if mibBuilder.loadTexts:
    ifMauIndex.setDescription("This variable uniquely identifies the MAU described by this entry from among other MAUs connected to the same interface (ifMauIfIndex).")
_IfMauType_Type = AutonomousType
_IfMauType_Object = MibTableColumn
ifMauType = _IfMauType_Object(
    (1, 3, 6, 1, 2, 1, 26, 2, 1, 1, 3),
    _IfMauType_Type()
)
ifMauType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ifMauType.setStatus("current")
if mibBuilder.loadTexts:
    ifMauType.setReference("[IEEE802.3], 30.5.1.1.2, aMAUType.")
if mibBuilder.loadTexts:
    ifMauType.setDescription("This object identifies the MAU type. Values for standard IEEE 802.3 MAU types are defined in the IANA maintained IANA-MAU-MIB module, as OBJECT-IDENTITIES of dot3MauType. If the MAU type is unknown, the object identifier zeroDotZero is returned. This object represents the operational type of the MAU, as determined by either 1) the result of the auto-negotiation function or 2) if auto-negotiation is not enabled or is not implemented for this MAU, by the value of the object ifMauDefaultType. In case 2), a set to the object ifMauDefaultType will force the MAU into the new operating mode.")


class _IfMauStatus_Type(Integer32):
    """Custom type ifMauStatus based on Integer32"""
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
        *(("other", 1),
          ("unknown", 2),
          ("operational", 3),
          ("standby", 4),
          ("shutdown", 5),
          ("reset", 6))
    )


_IfMauStatus_Type.__name__ = "Integer32"
_IfMauStatus_Object = MibTableColumn
ifMauStatus = _IfMauStatus_Object(
    (1, 3, 6, 1, 2, 1, 26, 2, 1, 1, 4),
    _IfMauStatus_Type()
)
ifMauStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ifMauStatus.setStatus("current")
if mibBuilder.loadTexts:
    ifMauStatus.setReference("[IEEE802.3], 30.5.1.1.7, aMAUAdminState, 30.5.1.2.2, acMAUAdminControl, and 30.5.1.2.1, acResetMAU.")
if mibBuilder.loadTexts:
    ifMauStatus.setDescription("The current state of the MAU. This object MAY be implemented as a read-only object by those agents and MAUs that do not implement software control of the MAU state. Some agents may not support setting the value of this object to some of the enumerated values. The value other(1) is returned if the MAU is in a state other than one of the states 2 through 6. The value unknown(2) is returned when the MAU's true state is unknown; for example, when it is being initialized. A MAU in the operational(3) state is fully functional; it operates, and passes signals to its attached DTE or repeater port in accordance to its specification. A MAU in standby(4) state forces DI and CI to idle and the media transmitter to idle or fault, if supported. Standby(4) mode only applies to link type MAUs. The state of ifMauMediaAvailable is unaffected. A MAU in shutdown(5) state assumes the same condition on DI, CI, and the media transmitter, as though it were powered down or not connected. The MAU MAY return other(1) value for the ifMauJabberState and ifMauMediaAvailable objects when it is in this state. For an AUI, this state will remove power from the AUI. Setting this variable to the value reset(6) resets the MAU in the same manner as a power-off, power-on cycle of at least one-half second would. The agent is not required to return the value reset(6). Setting this variable to the value operational(3), standby(4), or shutdown(5) causes the MAU to assume the respective state, except that setting a mixing-type MAU or an AUI to standby(4) will cause the MAU to enter the shutdown state.")
_IfMauMediaAvailable_Type = IANAifMauMediaAvailable
_IfMauMediaAvailable_Object = MibTableColumn
ifMauMediaAvailable = _IfMauMediaAvailable_Object(
    (1, 3, 6, 1, 2, 1, 26, 2, 1, 1, 5),
    _IfMauMediaAvailable_Type()
)
ifMauMediaAvailable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ifMauMediaAvailable.setStatus("current")
if mibBuilder.loadTexts:
    ifMauMediaAvailable.setReference("[IEEE802.3], 30.5.1.1.4, aMediaAvailable.")
if mibBuilder.loadTexts:
    ifMauMediaAvailable.setDescription("This object identifies Media Available state of the MAU, complementary to the ifMauStatus. Values for the standard IEEE 802.3 Media Available states are defined in the IANA maintained IANA-MAU-MIB module, as IANAifMauMediaAvailable TC.")
_IfMauMediaAvailableStateExits_Type = Counter32
_IfMauMediaAvailableStateExits_Object = MibTableColumn
ifMauMediaAvailableStateExits = _IfMauMediaAvailableStateExits_Object(
    (1, 3, 6, 1, 2, 1, 26, 2, 1, 1, 6),
    _IfMauMediaAvailableStateExits_Type()
)
ifMauMediaAvailableStateExits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ifMauMediaAvailableStateExits.setStatus("current")
if mibBuilder.loadTexts:
    ifMauMediaAvailableStateExits.setReference("[IEEE802.3], 30.5.1.1.5, aLoseMediaCounter. RFC 2863, ifCounterDiscontinuityTime.")
if mibBuilder.loadTexts:
    ifMauMediaAvailableStateExits.setDescription("A count of the number of times that ifMauMediaAvailable for this MAU instance leaves the state available(3). Discontinuities in the value of this counter can occur at re-initialization of the management system and at other times, as indicated by the value of ifCounterDiscontinuityTime.")


class _IfMauJabberState_Type(Integer32):
    """Custom type ifMauJabberState based on Integer32"""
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
        *(("other", 1),
          ("unknown", 2),
          ("noJabber", 3),
          ("jabbering", 4))
    )


_IfMauJabberState_Type.__name__ = "Integer32"
_IfMauJabberState_Object = MibTableColumn
ifMauJabberState = _IfMauJabberState_Object(
    (1, 3, 6, 1, 2, 1, 26, 2, 1, 1, 7),
    _IfMauJabberState_Type()
)
ifMauJabberState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ifMauJabberState.setStatus("current")
if mibBuilder.loadTexts:
    ifMauJabberState.setReference("[IEEE802.3], 30.5.1.1.6, aJabber.jabberFlag.")
if mibBuilder.loadTexts:
    ifMauJabberState.setDescription("The value other(1) is returned if the jabber state is not 2, 3, or 4. The agent MUST always return other(1) for MAU type dot3MauTypeAUI. The value unknown(2) is returned when the MAU's true state is unknown; for example, when it is being initialized. If the MAU is not jabbering the agent returns noJabber(3). This is the 'normal' state. If the MAU is in jabber state the agent returns the jabbering(4) value.")
_IfMauJabberingStateEnters_Type = Counter32
_IfMauJabberingStateEnters_Object = MibTableColumn
ifMauJabberingStateEnters = _IfMauJabberingStateEnters_Object(
    (1, 3, 6, 1, 2, 1, 26, 2, 1, 1, 8),
    _IfMauJabberingStateEnters_Type()
)
ifMauJabberingStateEnters.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ifMauJabberingStateEnters.setStatus("current")
if mibBuilder.loadTexts:
    ifMauJabberingStateEnters.setReference("[IEEE802.3], 30.5.1.1.6, aJabber.jabberCounter. RFC 2863, ifCounterDiscontinuityTime.")
if mibBuilder.loadTexts:
    ifMauJabberingStateEnters.setDescription("A count of the number of times that mauJabberState for this MAU instance enters the state jabbering(4). This counter will always indicate zero for MAUs of type dot3MauTypeAUI and those of speeds above 10Mbps. Discontinuities in the value of this counter can occur at re-initialization of the management system and at other times, as indicated by the value of ifCounterDiscontinuityTime.")
_IfMauFalseCarriers_Type = Counter32
_IfMauFalseCarriers_Object = MibTableColumn
ifMauFalseCarriers = _IfMauFalseCarriers_Object(
    (1, 3, 6, 1, 2, 1, 26, 2, 1, 1, 9),
    _IfMauFalseCarriers_Type()
)
ifMauFalseCarriers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ifMauFalseCarriers.setStatus("current")
if mibBuilder.loadTexts:
    ifMauFalseCarriers.setReference("[IEEE802.3], 30.5.1.1.10, aFalseCarriers. RFC 2863, ifCounterDiscontinuityTime.")
if mibBuilder.loadTexts:
    ifMauFalseCarriers.setDescription("A count of the number of false carrier events during IDLE in 100BASE-X and 1000BASE-X links. For all other MAU types, this counter will always indicate zero. This counter does not increment at the symbol rate. It can increment after a valid carrier completion at a maximum rate of once per 100 ms for 100BASE-X and once per 10us for 1000BASE-X until the next CarrierEvent. This counter can roll over very quickly. A management station is advised to poll the ifMauHCFalseCarriers instead of this counter in order to avoid loss of information. Discontinuities in the value of this counter can occur at re-initialization of the management system and at other times, as indicated by the value of ifCounterDiscontinuityTime.")
_IfMauTypeList_Type = Integer32
_IfMauTypeList_Object = MibTableColumn
ifMauTypeList = _IfMauTypeList_Object(
    (1, 3, 6, 1, 2, 1, 26, 2, 1, 1, 10),
    _IfMauTypeList_Type()
)
ifMauTypeList.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ifMauTypeList.setStatus("deprecated")
if mibBuilder.loadTexts:
    ifMauTypeList.setDescription("********* THIS OBJECT IS DEPRECATED ********** This object has been deprecated in favour of ifMauTypeListBits. A value that uniquely identifies the set of possible IEEE 802.3 types that the MAU could be. The value is a sum that initially takes the value zero. Then, for each type capability of this MAU, 2 raised to the power noted below is added to the sum. For example, a MAU that has the capability to be only 10BASE-T would have a value of 512 (2**9). In contrast, a MAU that supports both 10Base-T (full duplex) and 100BASE-TX (full duplex) would have a value of ((2**11) + (2**16)), or 67584. The powers of 2 assigned to the capabilities are these: Power Capability 0 other or unknown 1 AUI 2 10BASE-5 3 FOIRL 4 10BASE-2 5 10BASE-T duplex mode unknown 6 10BASE-FP 7 10BASE-FB 8 10BASE-FL duplex mode unknown 9 10BROAD36 10 10BASE-T half duplex mode 11 10BASE-T full duplex mode 12 10BASE-FL half duplex mode 13 10BASE-FL full duplex mode 14 100BASE-T4 15 100BASE-TX half duplex mode 16 100BASE-TX full duplex mode 17 100BASE-FX half duplex mode 18 100BASE-FX full duplex mode 19 100BASE-T2 half duplex mode 20 100BASE-T2 full duplex mode If auto-negotiation is present on this MAU, this object will map to ifMauAutoNegCapability.")
_IfMauDefaultType_Type = AutonomousType
_IfMauDefaultType_Object = MibTableColumn
ifMauDefaultType = _IfMauDefaultType_Object(
    (1, 3, 6, 1, 2, 1, 26, 2, 1, 1, 11),
    _IfMauDefaultType_Type()
)
ifMauDefaultType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ifMauDefaultType.setStatus("current")
if mibBuilder.loadTexts:
    ifMauDefaultType.setReference("[IEEE802.3], 30.5.1.1.1, aMAUID, and 22.2.4.1.4.")
if mibBuilder.loadTexts:
    ifMauDefaultType.setDescription("This object identifies the default administrative baseband MAU type to be used in conjunction with the operational MAU type denoted by ifMauType. The set of possible values for this object is the same as the set defined for the ifMauType object. This object represents the administratively-configured type of the MAU. If auto-negotiation is not enabled or is not implemented for this MAU, the value of this object determines the operational type of the MAU. In this case, a set to this object will force the MAU into the specified operating mode. If auto-negotiation is implemented and enabled for this MAU, the operational type of the MAU is determined by auto-negotiation, and the value of this object denotes the type to which the MAU will automatically revert if/when auto-negotiation is later disabled. NOTE TO IMPLEMENTORS: It may be necessary to provide for underlying hardware implementations which do not follow the exact behavior specified above. In particular, when ifMauAutoNegAdminStatus transitions from enabled to disabled, the agent implementation MUST ensure that the operational type of the MAU (as reported by ifMauType) correctly transitions to the value specified by this object, rather than continuing to operate at the value earlier determined by the auto-negotiation function.")
_IfMauAutoNegSupported_Type = TruthValue
_IfMauAutoNegSupported_Object = MibTableColumn
ifMauAutoNegSupported = _IfMauAutoNegSupported_Object(
    (1, 3, 6, 1, 2, 1, 26, 2, 1, 1, 12),
    _IfMauAutoNegSupported_Type()
)
ifMauAutoNegSupported.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ifMauAutoNegSupported.setStatus("current")
if mibBuilder.loadTexts:
    ifMauAutoNegSupported.setDescription("This object indicates whether or not auto-negotiation is supported on this MAU.")
_IfMauTypeListBits_Type = IANAifMauTypeListBits
_IfMauTypeListBits_Object = MibTableColumn
ifMauTypeListBits = _IfMauTypeListBits_Object(
    (1, 3, 6, 1, 2, 1, 26, 2, 1, 1, 13),
    _IfMauTypeListBits_Type()
)
ifMauTypeListBits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ifMauTypeListBits.setStatus("current")
if mibBuilder.loadTexts:
    ifMauTypeListBits.setDescription("A value that uniquely identifies the set of possible IEEE 802.3 types that the MAU could be. If auto-negotiation is present on this MAU, this object will map to ifMauAutoNegCapabilityBits. Note that this MAU may be capable of operating as a MAU type that is beyond the scope of this MIB. This is indicated by returning the bit value bOther in addition to any bit values for standard capabilities that are listed in the IANAifMauTypeListBits TC.")
_IfMauHCFalseCarriers_Type = Counter64
_IfMauHCFalseCarriers_Object = MibTableColumn
ifMauHCFalseCarriers = _IfMauHCFalseCarriers_Object(
    (1, 3, 6, 1, 2, 1, 26, 2, 1, 1, 14),
    _IfMauHCFalseCarriers_Type()
)
ifMauHCFalseCarriers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ifMauHCFalseCarriers.setStatus("current")
if mibBuilder.loadTexts:
    ifMauHCFalseCarriers.setReference("[IEEE802.3], 30.5.1.1.10, aFalseCarriers. RFC 2863, ifCounterDiscontinuityTime.")
if mibBuilder.loadTexts:
    ifMauHCFalseCarriers.setDescription("A count of the number of false carrier events during IDLE in 100BASE-X and 1000BASE-X links. For all other MAU types, this counter will always indicate zero. This counter does not increment at the symbol rate. This counter is a 64-bit version of ifMauFalseCarriers. Since the 32-bit version of this counter can roll over very quickly, management stations are advised to poll the 64-bit version instead, in order to avoid loss of information. Discontinuities in the value of this counter can occur at re-initialization of the management system and at other times, as indicated by the value of ifCounterDiscontinuityTime.")
_IfJackTable_Object = MibTable
ifJackTable = _IfJackTable_Object(
    (1, 3, 6, 1, 2, 1, 26, 2, 2)
)
if mibBuilder.loadTexts:
    ifJackTable.setStatus("current")
if mibBuilder.loadTexts:
    ifJackTable.setDescription("Information about the external jacks attached to MAUs attached to an interface.")
_IfJackEntry_Object = MibTableRow
ifJackEntry = _IfJackEntry_Object(
    (1, 3, 6, 1, 2, 1, 26, 2, 2, 1)
)
ifJackEntry.setIndexNames(
    (0, "MAU-MIB", "ifMauIfIndex"),
    (0, "MAU-MIB", "ifMauIndex"),
    (0, "MAU-MIB", "ifJackIndex"),
)
if mibBuilder.loadTexts:
    ifJackEntry.setStatus("current")
if mibBuilder.loadTexts:
    ifJackEntry.setDescription("An entry in the table, containing information about a particular jack.")


class _IfJackIndex_Type(Integer32):
    """Custom type ifJackIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_IfJackIndex_Type.__name__ = "Integer32"
_IfJackIndex_Object = MibTableColumn
ifJackIndex = _IfJackIndex_Object(
    (1, 3, 6, 1, 2, 1, 26, 2, 2, 1, 1),
    _IfJackIndex_Type()
)
ifJackIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ifJackIndex.setStatus("current")
if mibBuilder.loadTexts:
    ifJackIndex.setDescription("This variable uniquely identifies the jack described by this entry from among other jacks attached to the same MAU.")
_IfJackType_Type = IANAifJackType
_IfJackType_Object = MibTableColumn
ifJackType = _IfJackType_Object(
    (1, 3, 6, 1, 2, 1, 26, 2, 2, 1, 2),
    _IfJackType_Type()
)
ifJackType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ifJackType.setStatus("current")
if mibBuilder.loadTexts:
    ifJackType.setDescription("The jack connector type, as it appears on the outside of the system.")
_Dot3BroadMauBasicGroup_ObjectIdentity = ObjectIdentity
dot3BroadMauBasicGroup = _Dot3BroadMauBasicGroup_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 3)
)
_BroadMauBasicTable_Object = MibTable
broadMauBasicTable = _BroadMauBasicTable_Object(
    (1, 3, 6, 1, 2, 1, 26, 3, 1)
)
if mibBuilder.loadTexts:
    broadMauBasicTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    broadMauBasicTable.setDescription("********* THIS OBJECT IS DEPRECATED ********** This entire table has been deprecated. There have been no reported implementations of this table, and it is unlikely that there ever will be. IEEE recommends that broadband MAU types should not be used for new installations. Table of descriptive and status information about the broadband MAUs connected to interfaces.")
_BroadMauBasicEntry_Object = MibTableRow
broadMauBasicEntry = _BroadMauBasicEntry_Object(
    (1, 3, 6, 1, 2, 1, 26, 3, 1, 1)
)
broadMauBasicEntry.setIndexNames(
    (0, "MAU-MIB", "broadMauIfIndex"),
    (0, "MAU-MIB", "broadMauIndex"),
)
if mibBuilder.loadTexts:
    broadMauBasicEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    broadMauBasicEntry.setDescription("********* THIS OBJECT IS DEPRECATED ********** An entry in the table, containing information about a single broadband MAU.")
_BroadMauIfIndex_Type = InterfaceIndex
_BroadMauIfIndex_Object = MibTableColumn
broadMauIfIndex = _BroadMauIfIndex_Object(
    (1, 3, 6, 1, 2, 1, 26, 3, 1, 1, 1),
    _BroadMauIfIndex_Type()
)
broadMauIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    broadMauIfIndex.setStatus("deprecated")
if mibBuilder.loadTexts:
    broadMauIfIndex.setReference("RFC 2863, ifIndex.")
if mibBuilder.loadTexts:
    broadMauIfIndex.setDescription("********* THIS OBJECT IS DEPRECATED ********** This variable uniquely identifies the interface to which the MAU described by this entry is connected.")


class _BroadMauIndex_Type(Integer32):
    """Custom type broadMauIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_BroadMauIndex_Type.__name__ = "Integer32"
_BroadMauIndex_Object = MibTableColumn
broadMauIndex = _BroadMauIndex_Object(
    (1, 3, 6, 1, 2, 1, 26, 3, 1, 1, 2),
    _BroadMauIndex_Type()
)
broadMauIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    broadMauIndex.setStatus("deprecated")
if mibBuilder.loadTexts:
    broadMauIndex.setReference("[IEEE802.3], 30.5.1.1.1, aMAUID.")
if mibBuilder.loadTexts:
    broadMauIndex.setDescription("********* THIS OBJECT IS DEPRECATED ********** This variable uniquely identifies the MAU connected to interface broadMauIfIndex that is described by this entry.")


class _BroadMauXmtRcvSplitType_Type(Integer32):
    """Custom type broadMauXmtRcvSplitType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("single", 2),
          ("dual", 3))
    )


_BroadMauXmtRcvSplitType_Type.__name__ = "Integer32"
_BroadMauXmtRcvSplitType_Object = MibTableColumn
broadMauXmtRcvSplitType = _BroadMauXmtRcvSplitType_Object(
    (1, 3, 6, 1, 2, 1, 26, 3, 1, 1, 3),
    _BroadMauXmtRcvSplitType_Type()
)
broadMauXmtRcvSplitType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    broadMauXmtRcvSplitType.setStatus("deprecated")
if mibBuilder.loadTexts:
    broadMauXmtRcvSplitType.setReference("[IEEE802.3], 30.5.1.1.8, aBbMAUXmitRcvSplitType.")
if mibBuilder.loadTexts:
    broadMauXmtRcvSplitType.setDescription("********* THIS OBJECT IS DEPRECATED ********** This object indicates the type of frequency multiplexing/cabling system used to separate the transmit and receive paths for the 10BROAD36 MAU. The value other(1) is returned if the split type is not either single or dual. The value single(2) indicates a single cable system. The value dual(3) indicates a dual cable system, offset normally zero.")
_BroadMauXmtCarrierFreq_Type = Integer32
_BroadMauXmtCarrierFreq_Object = MibTableColumn
broadMauXmtCarrierFreq = _BroadMauXmtCarrierFreq_Object(
    (1, 3, 6, 1, 2, 1, 26, 3, 1, 1, 4),
    _BroadMauXmtCarrierFreq_Type()
)
broadMauXmtCarrierFreq.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    broadMauXmtCarrierFreq.setStatus("deprecated")
if mibBuilder.loadTexts:
    broadMauXmtCarrierFreq.setReference("[IEEE802.3], 30.5.1.1.9, aBroadbandFrequencies.xmitCarrierFrequency.")
if mibBuilder.loadTexts:
    broadMauXmtCarrierFreq.setDescription("********* THIS OBJECT IS DEPRECATED ********** This variable indicates the transmit carrier frequency of the 10BROAD36 MAU in MHz/4; that is, in units of 250 kHz.")
_BroadMauTranslationFreq_Type = Integer32
_BroadMauTranslationFreq_Object = MibTableColumn
broadMauTranslationFreq = _BroadMauTranslationFreq_Object(
    (1, 3, 6, 1, 2, 1, 26, 3, 1, 1, 5),
    _BroadMauTranslationFreq_Type()
)
broadMauTranslationFreq.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    broadMauTranslationFreq.setStatus("deprecated")
if mibBuilder.loadTexts:
    broadMauTranslationFreq.setReference("[IEEE802.3], 30.5.1.1.9, aBroadbandFrequencies.translationFrequency.")
if mibBuilder.loadTexts:
    broadMauTranslationFreq.setDescription("********* THIS OBJECT IS DEPRECATED ********** This variable indicates the translation offset frequency of the 10BROAD36 MAU in MHz/4; that is, in units of 250 kHz.")
_Dot3IfMauAutoNegGroup_ObjectIdentity = ObjectIdentity
dot3IfMauAutoNegGroup = _Dot3IfMauAutoNegGroup_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 5)
)
_IfMauAutoNegTable_Object = MibTable
ifMauAutoNegTable = _IfMauAutoNegTable_Object(
    (1, 3, 6, 1, 2, 1, 26, 5, 1)
)
if mibBuilder.loadTexts:
    ifMauAutoNegTable.setStatus("current")
if mibBuilder.loadTexts:
    ifMauAutoNegTable.setDescription("Configuration and status objects for the auto-negotiation function of MAUs attached to interfaces. The ifMauAutoNegTable applies to systems in which auto-negotiation is supported on one or more MAUs attached to interfaces. Note that if auto-negotiation is present and enabled, the ifMauType object reflects the result of the auto-negotiation function.")
_IfMauAutoNegEntry_Object = MibTableRow
ifMauAutoNegEntry = _IfMauAutoNegEntry_Object(
    (1, 3, 6, 1, 2, 1, 26, 5, 1, 1)
)
ifMauAutoNegEntry.setIndexNames(
    (0, "MAU-MIB", "ifMauIfIndex"),
    (0, "MAU-MIB", "ifMauIndex"),
)
if mibBuilder.loadTexts:
    ifMauAutoNegEntry.setStatus("current")
if mibBuilder.loadTexts:
    ifMauAutoNegEntry.setDescription("An entry in the table, containing configuration and status information for the auto-negotiation function of a particular MAU.")


class _IfMauAutoNegAdminStatus_Type(Integer32):
    """Custom type ifMauAutoNegAdminStatus based on Integer32"""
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


_IfMauAutoNegAdminStatus_Type.__name__ = "Integer32"
_IfMauAutoNegAdminStatus_Object = MibTableColumn
ifMauAutoNegAdminStatus = _IfMauAutoNegAdminStatus_Object(
    (1, 3, 6, 1, 2, 1, 26, 5, 1, 1, 1),
    _IfMauAutoNegAdminStatus_Type()
)
ifMauAutoNegAdminStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ifMauAutoNegAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    ifMauAutoNegAdminStatus.setReference("[IEEE802.3], 30.6.1.1.2, aAutoNegAdminState, and 30.6.1.2.2, acAutoNegAdminControl.")
if mibBuilder.loadTexts:
    ifMauAutoNegAdminStatus.setDescription("Setting this object to enabled(1) will cause the interface that has the auto-negotiation signaling ability to be enabled. If the value of this object is disabled(2) then the interface will act as it would if it had no auto-negotiation signaling. Under these conditions, an IEEE 802.3 MAU will immediately be forced to the state indicated by the value of the object ifMauDefaultType. NOTE TO IMPLEMENTORS: When ifMauAutoNegAdminStatus transitions from enabled to disabled, the agent implementation MUST ensure that the operational type of the MAU (as reported by ifMauType) correctly transitions to the value specified by the ifMauDefaultType object, rather than continuing to operate at the value earlier determined by the auto-negotiation function.")


class _IfMauAutoNegRemoteSignaling_Type(Integer32):
    """Custom type ifMauAutoNegRemoteSignaling based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("detected", 1),
          ("notdetected", 2))
    )


_IfMauAutoNegRemoteSignaling_Type.__name__ = "Integer32"
_IfMauAutoNegRemoteSignaling_Object = MibTableColumn
ifMauAutoNegRemoteSignaling = _IfMauAutoNegRemoteSignaling_Object(
    (1, 3, 6, 1, 2, 1, 26, 5, 1, 1, 2),
    _IfMauAutoNegRemoteSignaling_Type()
)
ifMauAutoNegRemoteSignaling.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ifMauAutoNegRemoteSignaling.setStatus("current")
if mibBuilder.loadTexts:
    ifMauAutoNegRemoteSignaling.setReference("[IEEE802.3], 30.6.1.1.3, aAutoNegRemoteSignaling.")
if mibBuilder.loadTexts:
    ifMauAutoNegRemoteSignaling.setDescription("A value indicating whether the remote end of the link is using auto-negotiation signaling. It takes the value detected(1) if and only if, during the previous link negotiation, FLP Bursts were received.")


class _IfMauAutoNegConfig_Type(Integer32):
    """Custom type ifMauAutoNegConfig based on Integer32"""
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
        *(("other", 1),
          ("configuring", 2),
          ("complete", 3),
          ("disabled", 4),
          ("parallelDetectFail", 5))
    )


_IfMauAutoNegConfig_Type.__name__ = "Integer32"
_IfMauAutoNegConfig_Object = MibTableColumn
ifMauAutoNegConfig = _IfMauAutoNegConfig_Object(
    (1, 3, 6, 1, 2, 1, 26, 5, 1, 1, 4),
    _IfMauAutoNegConfig_Type()
)
ifMauAutoNegConfig.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ifMauAutoNegConfig.setStatus("current")
if mibBuilder.loadTexts:
    ifMauAutoNegConfig.setReference("[IEEE802.3], 30.6.1.1.4, aAutoNegAutoConfig.")
if mibBuilder.loadTexts:
    ifMauAutoNegConfig.setDescription("A value indicating the current status of the auto-negotiation process. The enumeration parallelDetectFail(5) maps to a failure in parallel detection as defined in 28.2.3.1 of [IEEE802.3].")
_IfMauAutoNegCapability_Type = Integer32
_IfMauAutoNegCapability_Object = MibTableColumn
ifMauAutoNegCapability = _IfMauAutoNegCapability_Object(
    (1, 3, 6, 1, 2, 1, 26, 5, 1, 1, 5),
    _IfMauAutoNegCapability_Type()
)
ifMauAutoNegCapability.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ifMauAutoNegCapability.setStatus("deprecated")
if mibBuilder.loadTexts:
    ifMauAutoNegCapability.setReference("[IEEE802.3], 30.6.1.1.5, aAutoNegLocalTechnologyAbility.")
if mibBuilder.loadTexts:
    ifMauAutoNegCapability.setDescription("********* THIS OBJECT IS DEPRECATED ********** This object has been deprecated in favour of ifMauAutoNegCapabilityBits. A value that uniquely identifies the set of capabilities of the local auto-negotiation entity. The value is a sum that initially takes the value zero. Then, for each capability of this interface, 2 raised to the power noted below is added to the sum. For example, an interface that has the capability to support only 100Base-TX half duplex would have a value of 32768 (2**15). In contrast, an interface that supports both 100Base-TX half duplex and 100Base-TX full duplex would have a value of 98304 ((2**15) + (2**16)). The powers of 2 assigned to the capabilities are these: Power Capability 0 other or unknown (1-9) (reserved) 10 10BASE-T half duplex mode 11 10BASE-T full duplex mode 12 (reserved) 13 (reserved) 14 100BASE-T4 15 100BASE-TX half duplex mode 16 100BASE-TX full duplex mode 17 (reserved) 18 (reserved) 19 100BASE-T2 half duplex mode 20 100BASE-T2 full duplex mode Note that interfaces that support this MIB may have capabilities that extend beyond the scope of this MIB.")
_IfMauAutoNegCapAdvertised_Type = Integer32
_IfMauAutoNegCapAdvertised_Object = MibTableColumn
ifMauAutoNegCapAdvertised = _IfMauAutoNegCapAdvertised_Object(
    (1, 3, 6, 1, 2, 1, 26, 5, 1, 1, 6),
    _IfMauAutoNegCapAdvertised_Type()
)
ifMauAutoNegCapAdvertised.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ifMauAutoNegCapAdvertised.setStatus("deprecated")
if mibBuilder.loadTexts:
    ifMauAutoNegCapAdvertised.setReference("[IEEE802.3], 30.6.1.1.6, aAutoNegAdvertisedTechnologyAbility.")
if mibBuilder.loadTexts:
    ifMauAutoNegCapAdvertised.setDescription("********* THIS OBJECT IS DEPRECATED ********** This object has been deprecated in favour of ifMauAutoNegCapAdvertisedBits. A value that uniquely identifies the set of capabilities advertised by the local auto-negotiation entity. Refer to ifMauAutoNegCapability for a description of the possible values of this object. Capabilities in this object that are not available in ifMauAutoNegCapability cannot be enabled.")
_IfMauAutoNegCapReceived_Type = Integer32
_IfMauAutoNegCapReceived_Object = MibTableColumn
ifMauAutoNegCapReceived = _IfMauAutoNegCapReceived_Object(
    (1, 3, 6, 1, 2, 1, 26, 5, 1, 1, 7),
    _IfMauAutoNegCapReceived_Type()
)
ifMauAutoNegCapReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ifMauAutoNegCapReceived.setStatus("deprecated")
if mibBuilder.loadTexts:
    ifMauAutoNegCapReceived.setReference("[IEEE802.3], 30.6.1.1.7, aAutoNegReceivedTechnologyAbility.")
if mibBuilder.loadTexts:
    ifMauAutoNegCapReceived.setDescription("********* THIS OBJECT IS DEPRECATED ********** This object has been deprecated in favour of ifMauAutoNegCapReceivedBits. A value that uniquely identifies the set of capabilities received from the remote auto-negotiation entity. Refer to ifMauAutoNegCapability for a description of the possible values of this object. Note that interfaces that support this MIB may be attached to remote auto-negotiation entities that have capabilities beyond the scope of this MIB.")


class _IfMauAutoNegRestart_Type(Integer32):
    """Custom type ifMauAutoNegRestart based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("restart", 1),
          ("norestart", 2))
    )


_IfMauAutoNegRestart_Type.__name__ = "Integer32"
_IfMauAutoNegRestart_Object = MibTableColumn
ifMauAutoNegRestart = _IfMauAutoNegRestart_Object(
    (1, 3, 6, 1, 2, 1, 26, 5, 1, 1, 8),
    _IfMauAutoNegRestart_Type()
)
ifMauAutoNegRestart.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ifMauAutoNegRestart.setStatus("current")
if mibBuilder.loadTexts:
    ifMauAutoNegRestart.setReference("[IEEE802.3], 30.6.1.2.1, acAutoNegRestartAutoConfig.")
if mibBuilder.loadTexts:
    ifMauAutoNegRestart.setDescription("If the value of this object is set to restart(1) then this will force auto-negotiation to begin link renegotiation. If auto-negotiation signaling is disabled, a write to this object has no effect. Setting the value of this object to norestart(2) has no effect.")
_IfMauAutoNegCapabilityBits_Type = IANAifMauAutoNegCapBits
_IfMauAutoNegCapabilityBits_Object = MibTableColumn
ifMauAutoNegCapabilityBits = _IfMauAutoNegCapabilityBits_Object(
    (1, 3, 6, 1, 2, 1, 26, 5, 1, 1, 9),
    _IfMauAutoNegCapabilityBits_Type()
)
ifMauAutoNegCapabilityBits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ifMauAutoNegCapabilityBits.setStatus("current")
if mibBuilder.loadTexts:
    ifMauAutoNegCapabilityBits.setReference("[IEEE802.3], 30.6.1.1.5, aAutoNegLocalTechnologyAbility.")
if mibBuilder.loadTexts:
    ifMauAutoNegCapabilityBits.setDescription("A value that uniquely identifies the set of capabilities of the local auto-negotiation entity. Note that interfaces that support this MIB may have capabilities that extend beyond the scope of this MIB. Note that the local auto-negotiation entity may support some capabilities beyond the scope of this MIB. This is indicated by returning the bit value bOther in addition to any bit values for standard capabilities that are listed in the IANAifMauAutoNegCapBits TC.")
_IfMauAutoNegCapAdvertisedBits_Type = IANAifMauAutoNegCapBits
_IfMauAutoNegCapAdvertisedBits_Object = MibTableColumn
ifMauAutoNegCapAdvertisedBits = _IfMauAutoNegCapAdvertisedBits_Object(
    (1, 3, 6, 1, 2, 1, 26, 5, 1, 1, 10),
    _IfMauAutoNegCapAdvertisedBits_Type()
)
ifMauAutoNegCapAdvertisedBits.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ifMauAutoNegCapAdvertisedBits.setStatus("current")
if mibBuilder.loadTexts:
    ifMauAutoNegCapAdvertisedBits.setReference("[IEEE802.3], 30.6.1.1.6, aAutoNegAdvertisedTechnologyAbility.")
if mibBuilder.loadTexts:
    ifMauAutoNegCapAdvertisedBits.setDescription("A value that uniquely identifies the set of capabilities advertised by the local auto-negotiation entity. Capabilities in this object that are not available in ifMauAutoNegCapabilityBits cannot be enabled. Note that the local auto-negotiation entity may advertise some capabilities beyond the scope of this MIB. This is indicated by returning the bit value bOther in addition to any bit values for standard capabilities that are listed in the IANAifMauAutoNegCapBits TC.")
_IfMauAutoNegCapReceivedBits_Type = IANAifMauAutoNegCapBits
_IfMauAutoNegCapReceivedBits_Object = MibTableColumn
ifMauAutoNegCapReceivedBits = _IfMauAutoNegCapReceivedBits_Object(
    (1, 3, 6, 1, 2, 1, 26, 5, 1, 1, 11),
    _IfMauAutoNegCapReceivedBits_Type()
)
ifMauAutoNegCapReceivedBits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ifMauAutoNegCapReceivedBits.setStatus("current")
if mibBuilder.loadTexts:
    ifMauAutoNegCapReceivedBits.setReference("[IEEE802.3], 30.6.1.1.7, aAutoNegReceivedTechnologyAbility.")
if mibBuilder.loadTexts:
    ifMauAutoNegCapReceivedBits.setDescription("A value that uniquely identifies the set of capabilities received from the remote auto-negotiation entity. Note that interfaces that support this MIB may be attached to remote auto-negotiation entities that have capabilities beyond the scope of this MIB. This is indicated by returning the bit value bOther in addition to any bit values for standard capabilities that are listed in the IANAifMauAutoNegCapBits TC.")


class _IfMauAutoNegRemoteFaultAdvertised_Type(Integer32):
    """Custom type ifMauAutoNegRemoteFaultAdvertised based on Integer32"""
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
        *(("noError", 1),
          ("offline", 2),
          ("linkFailure", 3),
          ("autoNegError", 4))
    )


_IfMauAutoNegRemoteFaultAdvertised_Type.__name__ = "Integer32"
_IfMauAutoNegRemoteFaultAdvertised_Object = MibTableColumn
ifMauAutoNegRemoteFaultAdvertised = _IfMauAutoNegRemoteFaultAdvertised_Object(
    (1, 3, 6, 1, 2, 1, 26, 5, 1, 1, 12),
    _IfMauAutoNegRemoteFaultAdvertised_Type()
)
ifMauAutoNegRemoteFaultAdvertised.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ifMauAutoNegRemoteFaultAdvertised.setStatus("current")
if mibBuilder.loadTexts:
    ifMauAutoNegRemoteFaultAdvertised.setReference("[IEEE802.3], 30.6.1.1.6, aAutoNegAdvertisedTechnologyAbility.")
if mibBuilder.loadTexts:
    ifMauAutoNegRemoteFaultAdvertised.setDescription("A value that identifies any local fault indications that this MAU has detected and will advertise at the next auto-negotiation interaction for 1000Mbps MAUs.")


class _IfMauAutoNegRemoteFaultReceived_Type(Integer32):
    """Custom type ifMauAutoNegRemoteFaultReceived based on Integer32"""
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
        *(("noError", 1),
          ("offline", 2),
          ("linkFailure", 3),
          ("autoNegError", 4))
    )


_IfMauAutoNegRemoteFaultReceived_Type.__name__ = "Integer32"
_IfMauAutoNegRemoteFaultReceived_Object = MibTableColumn
ifMauAutoNegRemoteFaultReceived = _IfMauAutoNegRemoteFaultReceived_Object(
    (1, 3, 6, 1, 2, 1, 26, 5, 1, 1, 13),
    _IfMauAutoNegRemoteFaultReceived_Type()
)
ifMauAutoNegRemoteFaultReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ifMauAutoNegRemoteFaultReceived.setStatus("current")
if mibBuilder.loadTexts:
    ifMauAutoNegRemoteFaultReceived.setReference("[IEEE802.3], 30.6.1.1.7, aAutoNegReceivedTechnologyAbility.")
if mibBuilder.loadTexts:
    ifMauAutoNegRemoteFaultReceived.setDescription("A value that identifies any fault indications received from the far end of a link by the local auto-negotiation entity for 1000Mbps MAUs.")
_MauModConf_ObjectIdentity = ObjectIdentity
mauModConf = _MauModConf_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 6, 1)
)
_MauModCompls_ObjectIdentity = ObjectIdentity
mauModCompls = _MauModCompls_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 6, 1, 1)
)
_MauModObjGrps_ObjectIdentity = ObjectIdentity
mauModObjGrps = _MauModObjGrps_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 6, 1, 2)
)
_MauModNotGrps_ObjectIdentity = ObjectIdentity
mauModNotGrps = _MauModNotGrps_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 26, 6, 1, 3)
)

# Managed Objects groups

mauRpGrpBasic = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 26, 6, 1, 2, 1)
)
mauRpGrpBasic.setObjects(
      *(("MAU-MIB", "rpMauGroupIndex"),
        ("MAU-MIB", "rpMauPortIndex"),
        ("MAU-MIB", "rpMauIndex"),
        ("MAU-MIB", "rpMauType"),
        ("MAU-MIB", "rpMauStatus"),
        ("MAU-MIB", "rpMauMediaAvailable"),
        ("MAU-MIB", "rpMauMediaAvailableStateExits"),
        ("MAU-MIB", "rpMauJabberState"),
        ("MAU-MIB", "rpMauJabberingStateEnters"))
)
if mibBuilder.loadTexts:
    mauRpGrpBasic.setStatus("current")
if mibBuilder.loadTexts:
    mauRpGrpBasic.setDescription("Basic conformance group for MAUs attached to repeater ports. This group is also the conformance specification for RFC 1515 implementations.")

mauRpGrp100Mbs = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 26, 6, 1, 2, 2)
)
mauRpGrp100Mbs.setObjects(
    ("MAU-MIB", "rpMauFalseCarriers")
)
if mibBuilder.loadTexts:
    mauRpGrp100Mbs.setStatus("current")
if mibBuilder.loadTexts:
    mauRpGrp100Mbs.setDescription("Conformance group for MAUs attached to repeater ports with 100 Mb/s or greater capability.")

mauRpGrpJack = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 26, 6, 1, 2, 3)
)
mauRpGrpJack.setObjects(
    ("MAU-MIB", "rpJackType")
)
if mibBuilder.loadTexts:
    mauRpGrpJack.setStatus("current")
if mibBuilder.loadTexts:
    mauRpGrpJack.setDescription("Conformance group for MAUs attached to repeater ports with managed jacks.")

mauIfGrpBasic = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 26, 6, 1, 2, 4)
)
mauIfGrpBasic.setObjects(
      *(("MAU-MIB", "ifMauIfIndex"),
        ("MAU-MIB", "ifMauIndex"),
        ("MAU-MIB", "ifMauType"),
        ("MAU-MIB", "ifMauStatus"),
        ("MAU-MIB", "ifMauMediaAvailable"),
        ("MAU-MIB", "ifMauMediaAvailableStateExits"),
        ("MAU-MIB", "ifMauJabberState"),
        ("MAU-MIB", "ifMauJabberingStateEnters"))
)
if mibBuilder.loadTexts:
    mauIfGrpBasic.setStatus("current")
if mibBuilder.loadTexts:
    mauIfGrpBasic.setDescription("Basic conformance group for MAUs attached to interfaces. This group also provides a conformance specification for RFC 1515 implementations.")

mauIfGrp100Mbs = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 26, 6, 1, 2, 5)
)
mauIfGrp100Mbs.setObjects(
      *(("MAU-MIB", "ifMauFalseCarriers"),
        ("MAU-MIB", "ifMauTypeList"),
        ("MAU-MIB", "ifMauDefaultType"),
        ("MAU-MIB", "ifMauAutoNegSupported"))
)
if mibBuilder.loadTexts:
    mauIfGrp100Mbs.setStatus("deprecated")
if mibBuilder.loadTexts:
    mauIfGrp100Mbs.setDescription("********* THIS GROUP IS DEPRECATED ********** Conformance group for MAUs attached to interfaces with 100 Mb/s capability. This object group has been deprecated in favor of mauIfGrpHighCapacity.")

mauIfGrpJack = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 26, 6, 1, 2, 6)
)
mauIfGrpJack.setObjects(
    ("MAU-MIB", "ifJackType")
)
if mibBuilder.loadTexts:
    mauIfGrpJack.setStatus("current")
if mibBuilder.loadTexts:
    mauIfGrpJack.setDescription("Conformance group for MAUs attached to interfaces with managed jacks.")

mauIfGrpAutoNeg = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 26, 6, 1, 2, 7)
)
mauIfGrpAutoNeg.setObjects(
      *(("MAU-MIB", "ifMauAutoNegAdminStatus"),
        ("MAU-MIB", "ifMauAutoNegRemoteSignaling"),
        ("MAU-MIB", "ifMauAutoNegConfig"),
        ("MAU-MIB", "ifMauAutoNegCapability"),
        ("MAU-MIB", "ifMauAutoNegCapAdvertised"),
        ("MAU-MIB", "ifMauAutoNegCapReceived"),
        ("MAU-MIB", "ifMauAutoNegRestart"))
)
if mibBuilder.loadTexts:
    mauIfGrpAutoNeg.setStatus("deprecated")
if mibBuilder.loadTexts:
    mauIfGrpAutoNeg.setDescription("********* THIS GROUP IS DEPRECATED ********** Conformance group for MAUs attached to interfaces with managed auto-negotiation. This object group has been deprecated in favor of mauIfGrpAutoNeg2.")

mauBroadBasic = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 26, 6, 1, 2, 8)
)
mauBroadBasic.setObjects(
      *(("MAU-MIB", "broadMauIfIndex"),
        ("MAU-MIB", "broadMauIndex"),
        ("MAU-MIB", "broadMauXmtRcvSplitType"),
        ("MAU-MIB", "broadMauXmtCarrierFreq"),
        ("MAU-MIB", "broadMauTranslationFreq"))
)
if mibBuilder.loadTexts:
    mauBroadBasic.setStatus("deprecated")
if mibBuilder.loadTexts:
    mauBroadBasic.setDescription("********* THIS GROUP IS DEPRECATED ********** Conformance group for broadband MAUs attached to interfaces. This object group is deprecated. There have been no reported implementations of this group, and it was felt to be unlikely that there will be any future implementations.")

mauIfGrpHighCapacity = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 26, 6, 1, 2, 9)
)
mauIfGrpHighCapacity.setObjects(
      *(("MAU-MIB", "ifMauFalseCarriers"),
        ("MAU-MIB", "ifMauTypeListBits"),
        ("MAU-MIB", "ifMauDefaultType"),
        ("MAU-MIB", "ifMauAutoNegSupported"))
)
if mibBuilder.loadTexts:
    mauIfGrpHighCapacity.setStatus("current")
if mibBuilder.loadTexts:
    mauIfGrpHighCapacity.setDescription("Conformance group for MAUs attached to interfaces with 100 Mb/s or greater capability.")

mauIfGrpAutoNeg2 = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 26, 6, 1, 2, 10)
)
mauIfGrpAutoNeg2.setObjects(
      *(("MAU-MIB", "ifMauAutoNegAdminStatus"),
        ("MAU-MIB", "ifMauAutoNegRemoteSignaling"),
        ("MAU-MIB", "ifMauAutoNegConfig"),
        ("MAU-MIB", "ifMauAutoNegCapabilityBits"),
        ("MAU-MIB", "ifMauAutoNegCapAdvertisedBits"),
        ("MAU-MIB", "ifMauAutoNegCapReceivedBits"),
        ("MAU-MIB", "ifMauAutoNegRestart"))
)
if mibBuilder.loadTexts:
    mauIfGrpAutoNeg2.setStatus("current")
if mibBuilder.loadTexts:
    mauIfGrpAutoNeg2.setDescription("Conformance group for MAUs attached to interfaces with managed auto-negotiation.")

mauIfGrpAutoNeg1000Mbps = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 26, 6, 1, 2, 11)
)
mauIfGrpAutoNeg1000Mbps.setObjects(
      *(("MAU-MIB", "ifMauAutoNegRemoteFaultAdvertised"),
        ("MAU-MIB", "ifMauAutoNegRemoteFaultReceived"))
)
if mibBuilder.loadTexts:
    mauIfGrpAutoNeg1000Mbps.setStatus("current")
if mibBuilder.loadTexts:
    mauIfGrpAutoNeg1000Mbps.setDescription("Conformance group for 1000Mbps MAUs attached to interfaces with managed auto-negotiation.")

mauIfGrpHCStats = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 26, 6, 1, 2, 12)
)
mauIfGrpHCStats.setObjects(
    ("MAU-MIB", "ifMauHCFalseCarriers")
)
if mibBuilder.loadTexts:
    mauIfGrpHCStats.setStatus("current")
if mibBuilder.loadTexts:
    mauIfGrpHCStats.setDescription("Conformance for high capacity statistics for MAUs attached to interfaces.")


# Notification objects

rpMauJabberTrap = NotificationType(
    (1, 3, 6, 1, 2, 1, 26, 0, 1)
)
rpMauJabberTrap.setObjects(
    ("MAU-MIB", "rpMauJabberState")
)
if mibBuilder.loadTexts:
    rpMauJabberTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    rpMauJabberTrap.setDescription("This trap is sent whenever a managed repeater MAU enters the jabber state. The agent MUST throttle the generation of consecutive rpMauJabberTraps so that there is at least a five-second gap between them.")

ifMauJabberTrap = NotificationType(
    (1, 3, 6, 1, 2, 1, 26, 0, 2)
)
ifMauJabberTrap.setObjects(
    ("MAU-MIB", "ifMauJabberState")
)
if mibBuilder.loadTexts:
    ifMauJabberTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ifMauJabberTrap.setDescription("This trap is sent whenever a managed interface MAU enters the jabber state. The agent MUST throttle the generation of consecutive ifMauJabberTraps so that there is at least a five-second gap between them.")


# Notifications groups

rpMauNotifications = NotificationGroup(
    (1, 3, 6, 1, 2, 1, 26, 6, 1, 3, 1)
)
rpMauNotifications.setObjects(
    ("MAU-MIB", "rpMauJabberTrap")
)
if mibBuilder.loadTexts:
    rpMauNotifications.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    rpMauNotifications.setDescription("Notifications for repeater MAUs.")

ifMauNotifications = NotificationGroup(
    (1, 3, 6, 1, 2, 1, 26, 6, 1, 3, 2)
)
ifMauNotifications.setObjects(
    ("MAU-MIB", "ifMauJabberTrap")
)
if mibBuilder.loadTexts:
    ifMauNotifications.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ifMauNotifications.setDescription("Notifications for interface MAUs.")


# Agent capabilities


# Module compliance

mauModRpCompl = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 26, 6, 1, 1, 1)
)
mauModRpCompl.setObjects(
      *(("MAU-MIB", "mauRpGrpBasic"),
        ("MAU-MIB", "mauRpGrp100Mbs"),
        ("MAU-MIB", "mauRpGrpJack"),
        ("MAU-MIB", "rpMauNotifications"))
)
if mibBuilder.loadTexts:
    mauModRpCompl.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    mauModRpCompl.setDescription("******** THIS COMPLIANCE IS DEPRECATED ******** Compliance for MAUs attached to repeater ports. This compliance is deprecated and replaced by mauModRpCompl2, which corrects an oversight by allowing rpMauStatus to be implemented read-only.")

mauModIfCompl = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 26, 6, 1, 1, 2)
)
mauModIfCompl.setObjects(
      *(("MAU-MIB", "mauIfGrpBasic"),
        ("MAU-MIB", "mauIfGrp100Mbs"),
        ("MAU-MIB", "mauIfGrpJack"),
        ("MAU-MIB", "mauIfGrpAutoNeg"),
        ("MAU-MIB", "mauBroadBasic"),
        ("MAU-MIB", "ifMauNotifications"))
)
if mibBuilder.loadTexts:
    mauModIfCompl.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    mauModIfCompl.setDescription("******** THIS COMPLIANCE IS DEPRECATED ******** Compliance for MAUs attached to interfaces. This compliance is deprecated and replaced by mauModIfCompl2.")

mauModIfCompl2 = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 26, 6, 1, 1, 3)
)
mauModIfCompl2.setObjects(
      *(("MAU-MIB", "mauIfGrpBasic"),
        ("MAU-MIB", "mauIfGrpHighCapacity"),
        ("MAU-MIB", "mauIfGrpJack"),
        ("MAU-MIB", "mauIfGrpAutoNeg2"),
        ("MAU-MIB", "mauIfGrpAutoNeg1000Mbps"),
        ("MAU-MIB", "ifMauNotifications"))
)
if mibBuilder.loadTexts:
    mauModIfCompl2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    mauModIfCompl2.setDescription("******** THIS COMPLIANCE IS DEPRECATED ******** Compliance for MAUs attached to interfaces. This compliance is deprecated and replaced by mauModIfCompl3.")

mauModRpCompl2 = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 26, 6, 1, 1, 4)
)
mauModRpCompl2.setObjects(
      *(("MAU-MIB", "mauRpGrpBasic"),
        ("MAU-MIB", "mauRpGrp100Mbs"),
        ("MAU-MIB", "mauRpGrpJack"),
        ("MAU-MIB", "rpMauNotifications"))
)
if mibBuilder.loadTexts:
    mauModRpCompl2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mauModRpCompl2.setDescription("Compliance for MAUs attached to repeater ports. Note that compliance with this compliance statement requires compliance with the snmpRptrModCompl MODULE-COMPLIANCE statement of the SNMP-REPEATER-MIB (RFC 2108).")

mauModIfCompl3 = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 26, 6, 1, 1, 5)
)
mauModIfCompl3.setObjects(
      *(("MAU-MIB", "mauIfGrpBasic"),
        ("MAU-MIB", "mauIfGrpHighCapacity"),
        ("MAU-MIB", "mauIfGrpHCStats"),
        ("MAU-MIB", "mauIfGrpJack"),
        ("MAU-MIB", "mauIfGrpAutoNeg2"),
        ("MAU-MIB", "mauIfGrpAutoNeg1000Mbps"),
        ("MAU-MIB", "ifMauNotifications"))
)
if mibBuilder.loadTexts:
    mauModIfCompl3.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mauModIfCompl3.setDescription("Compliance for MAUs attached to interfaces. Note that compliance with this compliance statement requires compliance with the ifCompliance3 MODULE-COMPLIANCE statement of the IF-MIB (RFC 2863) and the dot3Compliance2 MODULE-COMPLIANCE statement of the EtherLike-MIB (RFC3635).")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "MAU-MIB",
    **{"JackType": JackType,
       "snmpDot3MauMgt": snmpDot3MauMgt,
       "snmpDot3MauTraps": snmpDot3MauTraps,
       "rpMauJabberTrap": rpMauJabberTrap,
       "ifMauJabberTrap": ifMauJabberTrap,
       "dot3RpMauBasicGroup": dot3RpMauBasicGroup,
       "rpMauTable": rpMauTable,
       "rpMauEntry": rpMauEntry,
       "rpMauGroupIndex": rpMauGroupIndex,
       "rpMauPortIndex": rpMauPortIndex,
       "rpMauIndex": rpMauIndex,
       "rpMauType": rpMauType,
       "rpMauStatus": rpMauStatus,
       "rpMauMediaAvailable": rpMauMediaAvailable,
       "rpMauMediaAvailableStateExits": rpMauMediaAvailableStateExits,
       "rpMauJabberState": rpMauJabberState,
       "rpMauJabberingStateEnters": rpMauJabberingStateEnters,
       "rpMauFalseCarriers": rpMauFalseCarriers,
       "rpJackTable": rpJackTable,
       "rpJackEntry": rpJackEntry,
       "rpJackIndex": rpJackIndex,
       "rpJackType": rpJackType,
       "dot3IfMauBasicGroup": dot3IfMauBasicGroup,
       "ifMauTable": ifMauTable,
       "ifMauEntry": ifMauEntry,
       "ifMauIfIndex": ifMauIfIndex,
       "ifMauIndex": ifMauIndex,
       "ifMauType": ifMauType,
       "ifMauStatus": ifMauStatus,
       "ifMauMediaAvailable": ifMauMediaAvailable,
       "ifMauMediaAvailableStateExits": ifMauMediaAvailableStateExits,
       "ifMauJabberState": ifMauJabberState,
       "ifMauJabberingStateEnters": ifMauJabberingStateEnters,
       "ifMauFalseCarriers": ifMauFalseCarriers,
       "ifMauTypeList": ifMauTypeList,
       "ifMauDefaultType": ifMauDefaultType,
       "ifMauAutoNegSupported": ifMauAutoNegSupported,
       "ifMauTypeListBits": ifMauTypeListBits,
       "ifMauHCFalseCarriers": ifMauHCFalseCarriers,
       "ifJackTable": ifJackTable,
       "ifJackEntry": ifJackEntry,
       "ifJackIndex": ifJackIndex,
       "ifJackType": ifJackType,
       "dot3BroadMauBasicGroup": dot3BroadMauBasicGroup,
       "broadMauBasicTable": broadMauBasicTable,
       "broadMauBasicEntry": broadMauBasicEntry,
       "broadMauIfIndex": broadMauIfIndex,
       "broadMauIndex": broadMauIndex,
       "broadMauXmtRcvSplitType": broadMauXmtRcvSplitType,
       "broadMauXmtCarrierFreq": broadMauXmtCarrierFreq,
       "broadMauTranslationFreq": broadMauTranslationFreq,
       "dot3IfMauAutoNegGroup": dot3IfMauAutoNegGroup,
       "ifMauAutoNegTable": ifMauAutoNegTable,
       "ifMauAutoNegEntry": ifMauAutoNegEntry,
       "ifMauAutoNegAdminStatus": ifMauAutoNegAdminStatus,
       "ifMauAutoNegRemoteSignaling": ifMauAutoNegRemoteSignaling,
       "ifMauAutoNegConfig": ifMauAutoNegConfig,
       "ifMauAutoNegCapability": ifMauAutoNegCapability,
       "ifMauAutoNegCapAdvertised": ifMauAutoNegCapAdvertised,
       "ifMauAutoNegCapReceived": ifMauAutoNegCapReceived,
       "ifMauAutoNegRestart": ifMauAutoNegRestart,
       "ifMauAutoNegCapabilityBits": ifMauAutoNegCapabilityBits,
       "ifMauAutoNegCapAdvertisedBits": ifMauAutoNegCapAdvertisedBits,
       "ifMauAutoNegCapReceivedBits": ifMauAutoNegCapReceivedBits,
       "ifMauAutoNegRemoteFaultAdvertised": ifMauAutoNegRemoteFaultAdvertised,
       "ifMauAutoNegRemoteFaultReceived": ifMauAutoNegRemoteFaultReceived,
       "mauMod": mauMod,
       "mauModConf": mauModConf,
       "mauModCompls": mauModCompls,
       "mauModRpCompl": mauModRpCompl,
       "mauModIfCompl": mauModIfCompl,
       "mauModIfCompl2": mauModIfCompl2,
       "mauModRpCompl2": mauModRpCompl2,
       "mauModIfCompl3": mauModIfCompl3,
       "mauModObjGrps": mauModObjGrps,
       "mauRpGrpBasic": mauRpGrpBasic,
       "mauRpGrp100Mbs": mauRpGrp100Mbs,
       "mauRpGrpJack": mauRpGrpJack,
       "mauIfGrpBasic": mauIfGrpBasic,
       "mauIfGrp100Mbs": mauIfGrp100Mbs,
       "mauIfGrpJack": mauIfGrpJack,
       "mauIfGrpAutoNeg": mauIfGrpAutoNeg,
       "mauBroadBasic": mauBroadBasic,
       "mauIfGrpHighCapacity": mauIfGrpHighCapacity,
       "mauIfGrpAutoNeg2": mauIfGrpAutoNeg2,
       "mauIfGrpAutoNeg1000Mbps": mauIfGrpAutoNeg1000Mbps,
       "mauIfGrpHCStats": mauIfGrpHCStats,
       "mauModNotGrps": mauModNotGrps,
       "rpMauNotifications": rpMauNotifications,
       "ifMauNotifications": ifMauNotifications}
)
