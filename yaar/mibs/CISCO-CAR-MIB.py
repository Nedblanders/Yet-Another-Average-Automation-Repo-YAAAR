# SNMP MIB module (CISCO-CAR-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CAR-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:08:33 2026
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

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex")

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

ciscoCarMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 113)
)
if mibBuilder.loadTexts:
    ciscoCarMIB.setRevisions(
        ("1997-07-18 00:00",
         "1900-02-18 00:00")
    )
if mibBuilder.loadTexts:
    ciscoCarMIB.setLastUpdated("0002180000Z")
if mibBuilder.loadTexts:
    ciscoCarMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoCarMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134-1706 USA Tel: +1 800 553-NETS E-mail: cs-qos@cisco.com")
if mibBuilder.loadTexts:
    ciscoCarMIB.setDescription("Cisco CAR MIB - Overview Cisco Weighted Rate-limit, known as Commited Access Rate (CAR), is a traffic control method which uses a set of rate limits to be applied to an interface for packet switching purpose. Each rate limit has a configurable action to be taken when a condition suffices. This MIB incorporates objects from the Cisco Rate-limit line interfaces. Its purpose is to provide Weighted Rate-Limit packet filtering information. ")


# Types definitions


# TEXTUAL-CONVENTIONS



class PacketSource(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("input", 1),
          ("output", 2))
    )

    if mibBuilder.loadTexts:
        description = "The source of the packet rate-limited for. input statistics of the input packets. output statistics of the output packets. "


class RateLimitType(TextualConvention, Integer32):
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
        *(("all", 1),
          ("quickAcc", 2),
          ("standardAcc", 3))
    )

    if mibBuilder.loadTexts:
        description = "The type of traffic rate-limited for. all all traffic. quickAcc traffic matches rate-limit's access list. standardAcc traffic matches standard access list. "


class RateLimitAction(TextualConvention, Integer32):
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
        *(("drop", 1),
          ("xmit", 2),
          ("continue", 3),
          ("precedXmit", 4),
          ("precedCont", 5))
    )

    if mibBuilder.loadTexts:
        description = "The action taken after evaluating the rate limit. drop drop the packet. xmit transmit the packet. continue continue to evaluate to the subsequent rate limits. precedXmit rewrite the IP precedence and transmit the packet. precedCont rewrite the IP precedence and allow it evaluated by subsequent rate limits. "


# MIB Managed Objects in the order of their OIDs

_CiscoCarMIBObjects_ObjectIdentity = ObjectIdentity
ciscoCarMIBObjects = _CiscoCarMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 113, 1)
)
_CcarConfigs_ObjectIdentity = ObjectIdentity
ccarConfigs = _CcarConfigs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 113, 1, 1)
)
_CcarConfigTable_Object = MibTable
ccarConfigTable = _CcarConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 113, 1, 1, 1)
)
if mibBuilder.loadTexts:
    ccarConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    ccarConfigTable.setDescription("A table of rate limit configuration entries. Rate Limit is a method of traffic control. It allows a set of rate limits to be configured and applied to packets flowing into/out of an interface to regulate network traffic.")
_CcarConfigEntry_Object = MibTableRow
ccarConfigEntry = _CcarConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 113, 1, 1, 1, 1)
)
ccarConfigEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-CAR-MIB", "ccarConfigDirection"),
    (0, "CISCO-CAR-MIB", "ccarConfigRowIndex"),
)
if mibBuilder.loadTexts:
    ccarConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccarConfigEntry.setDescription("A collection of rate-limit configuration objects on this interface. Entries in the ccarConfigTable is created and deleted via the rate-limit command line interface.")
_CcarConfigDirection_Type = PacketSource
_CcarConfigDirection_Object = MibTableColumn
ccarConfigDirection = _CcarConfigDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 113, 1, 1, 1, 1, 1),
    _CcarConfigDirection_Type()
)
ccarConfigDirection.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccarConfigDirection.setStatus("current")
if mibBuilder.loadTexts:
    ccarConfigDirection.setDescription("The data source for the Rate Limit object.")


class _CcarConfigRowIndex_Type(Integer32):
    """Custom type ccarConfigRowIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CcarConfigRowIndex_Type.__name__ = "Integer32"
_CcarConfigRowIndex_Object = MibTableColumn
ccarConfigRowIndex = _CcarConfigRowIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 113, 1, 1, 1, 1, 2),
    _CcarConfigRowIndex_Type()
)
ccarConfigRowIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccarConfigRowIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccarConfigRowIndex.setDescription("An arbitrary index for rate limit objects. It will increase as the list is traversed, but may skip.")
_CcarConfigType_Type = RateLimitType
_CcarConfigType_Object = MibTableColumn
ccarConfigType = _CcarConfigType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 113, 1, 1, 1, 1, 3),
    _CcarConfigType_Type()
)
ccarConfigType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccarConfigType.setStatus("current")
if mibBuilder.loadTexts:
    ccarConfigType.setDescription("The type of traffic rate-limited against.")
_CcarConfigAccIdx_Type = Integer32
_CcarConfigAccIdx_Object = MibTableColumn
ccarConfigAccIdx = _CcarConfigAccIdx_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 113, 1, 1, 1, 1, 4),
    _CcarConfigAccIdx_Type()
)
ccarConfigAccIdx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccarConfigAccIdx.setStatus("current")
if mibBuilder.loadTexts:
    ccarConfigAccIdx.setDescription("The index to the access list if RateLimitType is either quickAcc or standardAcc.")
_CcarConfigRate_Type = Integer32
_CcarConfigRate_Object = MibTableColumn
ccarConfigRate = _CcarConfigRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 113, 1, 1, 1, 1, 5),
    _CcarConfigRate_Type()
)
ccarConfigRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccarConfigRate.setStatus("current")
if mibBuilder.loadTexts:
    ccarConfigRate.setUnits("bits/second")
if mibBuilder.loadTexts:
    ccarConfigRate.setDescription("The comitted access rate. This is the sustained rate permitted by the rate limit.")
_CcarConfigLimit_Type = Integer32
_CcarConfigLimit_Object = MibTableColumn
ccarConfigLimit = _CcarConfigLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 113, 1, 1, 1, 1, 6),
    _CcarConfigLimit_Type()
)
ccarConfigLimit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccarConfigLimit.setStatus("current")
if mibBuilder.loadTexts:
    ccarConfigLimit.setUnits("bytes")
if mibBuilder.loadTexts:
    ccarConfigLimit.setDescription("The rate limit. The amout of traffic, in bytes, in excess of the committed access rate which will be instantaneously permitted by the rate limit.")
_CcarConfigExtLimit_Type = Integer32
_CcarConfigExtLimit_Object = MibTableColumn
ccarConfigExtLimit = _CcarConfigExtLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 113, 1, 1, 1, 1, 7),
    _CcarConfigExtLimit_Type()
)
ccarConfigExtLimit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccarConfigExtLimit.setStatus("current")
if mibBuilder.loadTexts:
    ccarConfigExtLimit.setUnits("bytes")
if mibBuilder.loadTexts:
    ccarConfigExtLimit.setDescription("The extended burst limit. The amount of traffic, in bytes, in excess of the burst limit which may be conditionnally permitted by the rate limit. The probability that the traffic is not permitted increases as the received burst increases. P(not permitted) = (BurstRate - ConfLimit) / (ConfLimitExt - ConfLimit).")
_CcarConfigConformAction_Type = RateLimitAction
_CcarConfigConformAction_Object = MibTableColumn
ccarConfigConformAction = _CcarConfigConformAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 113, 1, 1, 1, 1, 8),
    _CcarConfigConformAction_Type()
)
ccarConfigConformAction.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccarConfigConformAction.setStatus("current")
if mibBuilder.loadTexts:
    ccarConfigConformAction.setDescription("Action to be taken when the traffic is within the Rate Limit.")
_CcarConfigExceedAction_Type = RateLimitAction
_CcarConfigExceedAction_Object = MibTableColumn
ccarConfigExceedAction = _CcarConfigExceedAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 113, 1, 1, 1, 1, 9),
    _CcarConfigExceedAction_Type()
)
ccarConfigExceedAction.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccarConfigExceedAction.setStatus("current")
if mibBuilder.loadTexts:
    ccarConfigExceedAction.setDescription("Action to be taken when the traffic exceeds the Rate Limit.")
_CcarStats_ObjectIdentity = ObjectIdentity
ccarStats = _CcarStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 113, 1, 2)
)
_CcarStatTable_Object = MibTable
ccarStatTable = _CcarStatTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 113, 1, 2, 1)
)
if mibBuilder.loadTexts:
    ccarStatTable.setStatus("current")
if mibBuilder.loadTexts:
    ccarStatTable.setDescription("A table of rate limit status entries.")
_CcarStatEntry_Object = MibTableRow
ccarStatEntry = _CcarStatEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 113, 1, 2, 1, 1)
)
if mibBuilder.loadTexts:
    ccarStatEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccarStatEntry.setDescription("A collection of rate-limit status objects on this interface. Entries are created and deleted via the rate-limit command line interface.")
_CcarStatSwitchedPkts_Type = Counter32
_CcarStatSwitchedPkts_Object = MibTableColumn
ccarStatSwitchedPkts = _CcarStatSwitchedPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 113, 1, 2, 1, 1, 1),
    _CcarStatSwitchedPkts_Type()
)
ccarStatSwitchedPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccarStatSwitchedPkts.setStatus("current")
if mibBuilder.loadTexts:
    ccarStatSwitchedPkts.setUnits("packets")
if mibBuilder.loadTexts:
    ccarStatSwitchedPkts.setDescription("The counter of packets permitted by this rate limit.")
_CcarStatSwitchedBytes_Type = Counter32
_CcarStatSwitchedBytes_Object = MibTableColumn
ccarStatSwitchedBytes = _CcarStatSwitchedBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 113, 1, 2, 1, 1, 2),
    _CcarStatSwitchedBytes_Type()
)
ccarStatSwitchedBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccarStatSwitchedBytes.setStatus("current")
if mibBuilder.loadTexts:
    ccarStatSwitchedBytes.setUnits("bytes")
if mibBuilder.loadTexts:
    ccarStatSwitchedBytes.setDescription("The counter of bytes permitted by this interface.")
_CcarStatFilteredPkts_Type = Counter32
_CcarStatFilteredPkts_Object = MibTableColumn
ccarStatFilteredPkts = _CcarStatFilteredPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 113, 1, 2, 1, 1, 3),
    _CcarStatFilteredPkts_Type()
)
ccarStatFilteredPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccarStatFilteredPkts.setStatus("current")
if mibBuilder.loadTexts:
    ccarStatFilteredPkts.setUnits("packets")
if mibBuilder.loadTexts:
    ccarStatFilteredPkts.setDescription("The counter of packets which exceeded this rate limit.")
_CcarStatFilteredBytes_Type = Counter32
_CcarStatFilteredBytes_Object = MibTableColumn
ccarStatFilteredBytes = _CcarStatFilteredBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 113, 1, 2, 1, 1, 4),
    _CcarStatFilteredBytes_Type()
)
ccarStatFilteredBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccarStatFilteredBytes.setStatus("current")
if mibBuilder.loadTexts:
    ccarStatFilteredBytes.setUnits("bytes")
if mibBuilder.loadTexts:
    ccarStatFilteredBytes.setDescription("The counter of bytes which exceeded this rate limit.")
_CcarStatCurBurst_Type = Gauge32
_CcarStatCurBurst_Object = MibTableColumn
ccarStatCurBurst = _CcarStatCurBurst_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 113, 1, 2, 1, 1, 5),
    _CcarStatCurBurst_Type()
)
ccarStatCurBurst.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccarStatCurBurst.setStatus("current")
if mibBuilder.loadTexts:
    ccarStatCurBurst.setUnits("bytes")
if mibBuilder.loadTexts:
    ccarStatCurBurst.setDescription("The current received burst size.")
_CcarStatSwitchedPktsOverflow_Type = Counter32
_CcarStatSwitchedPktsOverflow_Object = MibTableColumn
ccarStatSwitchedPktsOverflow = _CcarStatSwitchedPktsOverflow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 113, 1, 2, 1, 1, 6),
    _CcarStatSwitchedPktsOverflow_Type()
)
ccarStatSwitchedPktsOverflow.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccarStatSwitchedPktsOverflow.setStatus("current")
if mibBuilder.loadTexts:
    ccarStatSwitchedPktsOverflow.setUnits("packets")
if mibBuilder.loadTexts:
    ccarStatSwitchedPktsOverflow.setDescription("The high-word of the counter of packets permitted by this rate limit. NOTE: The object ccarStatSwitchedPkts contains the lower 32 bits of the switched packet counts. If the number of switched packets is larger than what can be stored in a 32 bit value, then the high word value is stored in this object. As such SNMP Manager applications should combine this object along with the ccarStatSwitchedPkts object to come up with the 64-bit value. SNMP v2c or v3 Manager can use the ccarStatHCSwitchedPkts object directly (which is a 64-bit object).")
_CcarStatSwitchedBytesOverflow_Type = Counter32
_CcarStatSwitchedBytesOverflow_Object = MibTableColumn
ccarStatSwitchedBytesOverflow = _CcarStatSwitchedBytesOverflow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 113, 1, 2, 1, 1, 7),
    _CcarStatSwitchedBytesOverflow_Type()
)
ccarStatSwitchedBytesOverflow.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccarStatSwitchedBytesOverflow.setStatus("current")
if mibBuilder.loadTexts:
    ccarStatSwitchedBytesOverflow.setUnits("bytes")
if mibBuilder.loadTexts:
    ccarStatSwitchedBytesOverflow.setDescription("The high-word of the counter of bytes permitted by this interface. NOTE: The object ccarStatSwitchedBytes contains the lower 32 bits of the switched byte counts. If the number of switched bytes is larger than what can be stored in a 32 bit value, then the high word value is stored in this object. As such SNMP Manager applications should combine this object along with the ccarStatSwitchedBytes object to come up with the 64-bit value. SNMP v2c or v3 Manager can use the ccarStatHCSwitchedBytes object directly (which is a 64-bit object).")
_CcarStatFilteredPktsOverflow_Type = Counter32
_CcarStatFilteredPktsOverflow_Object = MibTableColumn
ccarStatFilteredPktsOverflow = _CcarStatFilteredPktsOverflow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 113, 1, 2, 1, 1, 8),
    _CcarStatFilteredPktsOverflow_Type()
)
ccarStatFilteredPktsOverflow.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccarStatFilteredPktsOverflow.setStatus("current")
if mibBuilder.loadTexts:
    ccarStatFilteredPktsOverflow.setUnits("packets")
if mibBuilder.loadTexts:
    ccarStatFilteredPktsOverflow.setDescription("The high-word of the counter of packets which exceeded this rate limit. NOTE: The object ccarStatFilteredPkts contains the lower 32 bits of the filtered packet counts. If the number of filtered packets is larger than what can be stored in a 32 bit value, then the high word value is stored in this object. As such SNMP Manager applications should combine this object along with the ccarStatFilteredPkts object to come up with the 64-bit value. SNMP v2c or v3 Manager can use the ccarStatHCFilteredPkts object directly (which is a 64-bit object).")
_CcarStatFilteredBytesOverflow_Type = Counter32
_CcarStatFilteredBytesOverflow_Object = MibTableColumn
ccarStatFilteredBytesOverflow = _CcarStatFilteredBytesOverflow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 113, 1, 2, 1, 1, 9),
    _CcarStatFilteredBytesOverflow_Type()
)
ccarStatFilteredBytesOverflow.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccarStatFilteredBytesOverflow.setStatus("current")
if mibBuilder.loadTexts:
    ccarStatFilteredBytesOverflow.setUnits("bytes")
if mibBuilder.loadTexts:
    ccarStatFilteredBytesOverflow.setDescription("The high-word of the counter of bytes which exceeded this rate limit. NOTE: The object ccarStatFilteredBytes contains the lower 32 bits of the filtered byte counts. If the number of filtered bytes is larger than what can be stored in a 32 bit value, then the high word value is stored in this object. As such SNMP Manager applications should combine this object along with the ccarStatFilteredBytes object to come up with the 64-bit value. SNMP v2c or v3 Manager can use the ccarStatHCFilteredBytes object directly (which is a 64-bit object).")
_CcarStatHCSwitchedPkts_Type = Counter64
_CcarStatHCSwitchedPkts_Object = MibTableColumn
ccarStatHCSwitchedPkts = _CcarStatHCSwitchedPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 113, 1, 2, 1, 1, 10),
    _CcarStatHCSwitchedPkts_Type()
)
ccarStatHCSwitchedPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccarStatHCSwitchedPkts.setStatus("current")
if mibBuilder.loadTexts:
    ccarStatHCSwitchedPkts.setUnits("packets")
if mibBuilder.loadTexts:
    ccarStatHCSwitchedPkts.setDescription("The counter of packets permitted by this rate limit. NOTE: This is a 64 bit (High Capacity) version of the ccarStatSwitchedPkts counter for use with SNMP v2c or v3 Managers")
_CcarStatHCSwitchedBytes_Type = Counter64
_CcarStatHCSwitchedBytes_Object = MibTableColumn
ccarStatHCSwitchedBytes = _CcarStatHCSwitchedBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 113, 1, 2, 1, 1, 11),
    _CcarStatHCSwitchedBytes_Type()
)
ccarStatHCSwitchedBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccarStatHCSwitchedBytes.setStatus("current")
if mibBuilder.loadTexts:
    ccarStatHCSwitchedBytes.setUnits("bytes")
if mibBuilder.loadTexts:
    ccarStatHCSwitchedBytes.setDescription("The counter of bytes permitted by this interface. NOTE: This is a 64 bit (High Capacity) version of the ccarStatSwitchedBytes counter for use with SNMP v2c or v3 Managers")
_CcarStatHCFilteredPkts_Type = Counter64
_CcarStatHCFilteredPkts_Object = MibTableColumn
ccarStatHCFilteredPkts = _CcarStatHCFilteredPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 113, 1, 2, 1, 1, 12),
    _CcarStatHCFilteredPkts_Type()
)
ccarStatHCFilteredPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccarStatHCFilteredPkts.setStatus("current")
if mibBuilder.loadTexts:
    ccarStatHCFilteredPkts.setUnits("packets")
if mibBuilder.loadTexts:
    ccarStatHCFilteredPkts.setDescription("The counter of packets which exceeded this rate limit. NOTE: This is a 64 bit (High Capacity) version of the ccarStatFilteredPkts counter for use with SNMP v2c or v3 Managers")
_CcarStatHCFilteredBytes_Type = Counter64
_CcarStatHCFilteredBytes_Object = MibTableColumn
ccarStatHCFilteredBytes = _CcarStatHCFilteredBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 113, 1, 2, 1, 1, 13),
    _CcarStatHCFilteredBytes_Type()
)
ccarStatHCFilteredBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccarStatHCFilteredBytes.setStatus("current")
if mibBuilder.loadTexts:
    ccarStatHCFilteredBytes.setUnits("bytes")
if mibBuilder.loadTexts:
    ccarStatHCFilteredBytes.setDescription("The counter of bytes which exceeded this rate limit. NOTE: This is a 64 bit (High Capacity) version of the ccarStatFilteredBytes counter for use with SNMP v2c or v3 Managers")
_CiscoCarMIBConformance_ObjectIdentity = ObjectIdentity
ciscoCarMIBConformance = _CiscoCarMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 113, 3)
)
_CiscoCarMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoCarMIBCompliances = _CiscoCarMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 113, 3, 1)
)
_CiscoCarMIBGroups_ObjectIdentity = ObjectIdentity
ciscoCarMIBGroups = _CiscoCarMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 113, 3, 2)
)
ccarConfigEntry.registerAugmentions(
    ("CISCO-CAR-MIB",
     "ccarStatEntry")
)
ccarStatEntry.setIndexNames(*ccarConfigEntry.getIndexNames())

# Managed Objects groups

ciscoCarMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 113, 3, 2, 1)
)
ciscoCarMIBGroup.setObjects(
      *(("CISCO-CAR-MIB", "ccarConfigType"),
        ("CISCO-CAR-MIB", "ccarConfigAccIdx"),
        ("CISCO-CAR-MIB", "ccarConfigRate"),
        ("CISCO-CAR-MIB", "ccarConfigLimit"),
        ("CISCO-CAR-MIB", "ccarConfigExtLimit"),
        ("CISCO-CAR-MIB", "ccarConfigConformAction"),
        ("CISCO-CAR-MIB", "ccarConfigExceedAction"),
        ("CISCO-CAR-MIB", "ccarStatSwitchedPkts"),
        ("CISCO-CAR-MIB", "ccarStatSwitchedBytes"),
        ("CISCO-CAR-MIB", "ccarStatFilteredPkts"),
        ("CISCO-CAR-MIB", "ccarStatFilteredBytes"),
        ("CISCO-CAR-MIB", "ccarStatCurBurst"))
)
if mibBuilder.loadTexts:
    ciscoCarMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCarMIBGroup.setDescription("A collection of objects providing CAR monitoring.")

ciscoCarMIBHCGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 113, 3, 2, 2)
)
ciscoCarMIBHCGroup.setObjects(
      *(("CISCO-CAR-MIB", "ccarStatSwitchedPktsOverflow"),
        ("CISCO-CAR-MIB", "ccarStatSwitchedBytesOverflow"),
        ("CISCO-CAR-MIB", "ccarStatFilteredPktsOverflow"),
        ("CISCO-CAR-MIB", "ccarStatFilteredBytesOverflow"),
        ("CISCO-CAR-MIB", "ccarStatHCSwitchedPkts"),
        ("CISCO-CAR-MIB", "ccarStatHCSwitchedBytes"),
        ("CISCO-CAR-MIB", "ccarStatHCFilteredPkts"),
        ("CISCO-CAR-MIB", "ccarStatHCFilteredBytes"))
)
if mibBuilder.loadTexts:
    ciscoCarMIBHCGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCarMIBHCGroup.setDescription("A collection of high capacity counters (64-bit) provided for CAR monitoring.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoCarMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 113, 3, 1, 1)
)
ciscoCarMIBCompliance.setObjects(
    ("CISCO-CAR-MIB", "ciscoCarMIBGroup")
)
if mibBuilder.loadTexts:
    ciscoCarMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCarMIBCompliance.setDescription("The compliance statement for entities which implement the CAR on a Cisco router.")

ciscoCarMIBComplianceHCCounters = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 113, 3, 1, 2)
)
ciscoCarMIBComplianceHCCounters.setObjects(
      *(("CISCO-CAR-MIB", "ciscoCarMIBGroup"),
        ("CISCO-CAR-MIB", "ciscoCarMIBHCGroup"))
)
if mibBuilder.loadTexts:
    ciscoCarMIBComplianceHCCounters.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCarMIBComplianceHCCounters.setDescription("The compliance statement for entities that implement 64-bit counters for Switched/Filtered Packet/Bytes objects for CAR on a Cisco router.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CAR-MIB",
    **{"PacketSource": PacketSource,
       "RateLimitType": RateLimitType,
       "RateLimitAction": RateLimitAction,
       "ciscoCarMIB": ciscoCarMIB,
       "ciscoCarMIBObjects": ciscoCarMIBObjects,
       "ccarConfigs": ccarConfigs,
       "ccarConfigTable": ccarConfigTable,
       "ccarConfigEntry": ccarConfigEntry,
       "ccarConfigDirection": ccarConfigDirection,
       "ccarConfigRowIndex": ccarConfigRowIndex,
       "ccarConfigType": ccarConfigType,
       "ccarConfigAccIdx": ccarConfigAccIdx,
       "ccarConfigRate": ccarConfigRate,
       "ccarConfigLimit": ccarConfigLimit,
       "ccarConfigExtLimit": ccarConfigExtLimit,
       "ccarConfigConformAction": ccarConfigConformAction,
       "ccarConfigExceedAction": ccarConfigExceedAction,
       "ccarStats": ccarStats,
       "ccarStatTable": ccarStatTable,
       "ccarStatEntry": ccarStatEntry,
       "ccarStatSwitchedPkts": ccarStatSwitchedPkts,
       "ccarStatSwitchedBytes": ccarStatSwitchedBytes,
       "ccarStatFilteredPkts": ccarStatFilteredPkts,
       "ccarStatFilteredBytes": ccarStatFilteredBytes,
       "ccarStatCurBurst": ccarStatCurBurst,
       "ccarStatSwitchedPktsOverflow": ccarStatSwitchedPktsOverflow,
       "ccarStatSwitchedBytesOverflow": ccarStatSwitchedBytesOverflow,
       "ccarStatFilteredPktsOverflow": ccarStatFilteredPktsOverflow,
       "ccarStatFilteredBytesOverflow": ccarStatFilteredBytesOverflow,
       "ccarStatHCSwitchedPkts": ccarStatHCSwitchedPkts,
       "ccarStatHCSwitchedBytes": ccarStatHCSwitchedBytes,
       "ccarStatHCFilteredPkts": ccarStatHCFilteredPkts,
       "ccarStatHCFilteredBytes": ccarStatHCFilteredBytes,
       "ciscoCarMIBConformance": ciscoCarMIBConformance,
       "ciscoCarMIBCompliances": ciscoCarMIBCompliances,
       "ciscoCarMIBCompliance": ciscoCarMIBCompliance,
       "ciscoCarMIBComplianceHCCounters": ciscoCarMIBComplianceHCCounters,
       "ciscoCarMIBGroups": ciscoCarMIBGroups,
       "ciscoCarMIBGroup": ciscoCarMIBGroup,
       "ciscoCarMIBHCGroup": ciscoCarMIBHCGroup}
)
