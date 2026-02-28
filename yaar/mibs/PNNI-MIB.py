# SNMP MIB module (PNNI-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\PNNI-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:06:25 2026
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

(AtmTrafficDescrParamIndex,) = mibBuilder.importSymbols(
    "ATM-TC-MIB",
    "AtmTrafficDescrParamIndex")

(InterfaceIndex,
 ifIndex) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex",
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
 enterprises,
 iso,
 zeroDotZero) = mibBuilder.importSymbols(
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
    "enterprises",
    "iso",
    "zeroDotZero")

(DisplayString,
 PhysAddress,
 RowStatus,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

pnniMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1)
)
if mibBuilder.loadTexts:
    pnniMIB.setRevisions(
        ("2002-04-24 00:00",
         "1997-03-01 00:00",
         "1996-02-27 00:00")
    )
if mibBuilder.loadTexts:
    pnniMIB.setLastUpdated("200204240000Z")
if mibBuilder.loadTexts:
    pnniMIB.setOrganization("The ATM Forum")
if mibBuilder.loadTexts:
    pnniMIB.setContactInfo("The ATM Forum 2570 West El Camino Real, Suite 304 Mountain View, CA 94040-1313 USA Phone: +1 415-949-6700 Fax: +1 415-949-6705 info@atmforum.com")
if mibBuilder.loadTexts:
    pnniMIB.setDescription("The MIB module for managing ATM Forum PNNI routing.")


# Types definitions


# TEXTUAL-CONVENTIONS



class PnniAtmAddr(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 0),
        ValueSizeConstraint(20, 20),
    )

    if mibBuilder.loadTexts:
        description = "The ATM address used by the network entity. The address types are: no address (0 octets), and NSAP (20 octets)."
    if mibBuilder.loadTexts:
        reference = "ATM Forum PNNI 1.0 Section 5.2"


class PnniNodeIndex(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )

    if mibBuilder.loadTexts:
        description = "An index that identifies a logical PNNI entity within the managed system. The distinguished value zero indicates the null instance or no instance in the PnniNodeCfgParentNodeIndex. In all other cases, the distinguished value zero indicates a logical entity within the switching system that manages routes only over non-PNNI interfaces. By default, only the node identified by node index one is created, and all PNNI interfaces are associated with that node."


class PnniNodeId(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(22, 22),
    )
    fixed_length = 22

    if mibBuilder.loadTexts:
        description = "A PNNI node ID - this is used to identify the logical PNNI node."
    if mibBuilder.loadTexts:
        reference = "ATM Forum PNNI 1.0 Section 5.3.3"


class PnniPortId(TextualConvention, Unsigned32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "A PNNI port ID - this is used to identify a point of attachment of a logical link to a given logical node. The values 0 and 0xffffffff have special meanings in certain contexts and do not identify a specific port. The distinguished value 0 indicates that no port is specified."
    if mibBuilder.loadTexts:
        reference = "ATM Forum PNNI 1.0 Section 5.3.4"


class PnniAggrToken(TextualConvention, Unsigned32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "A PNNI aggregation token - this is used to determine which links to a given neighbor node are to be aggregated and advertised as a single logical link."
    if mibBuilder.loadTexts:
        reference = "ATM Forum PNNI 1.0 Section 5.3.5"


class PnniPeerGroupId(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(14, 14),
    )
    fixed_length = 14

    if mibBuilder.loadTexts:
        description = "A PNNI peer group ID."
    if mibBuilder.loadTexts:
        reference = "ATM Forum PNNI 1.0 Section 5.3.2"


class PnniLevel(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 104),
    )

    if mibBuilder.loadTexts:
        description = "A PNNI routing level indicator."
    if mibBuilder.loadTexts:
        reference = "ATM Forum PNNI 1.0 Section 5.3.1"


class PnniSvccRccIndex(TextualConvention, Integer32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "The value of this object identifies the SVCC-based RCC for which the entry contains management information."


class AtmAddrPrefix(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(19, 19),
    )
    fixed_length = 19

    if mibBuilder.loadTexts:
        description = "A prefix of one or more ATM End System Addresses. The significant portion of a prefix is padded with zeros on the right to fill 19 octets."
    if mibBuilder.loadTexts:
        reference = "ATM Forum PNNI 1.0 Section 5.2"


class PnniPrefixLength(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 152),
    )

    if mibBuilder.loadTexts:
        description = "The number of bits that are significant in an ATM address prefix used by PNNI."
    if mibBuilder.loadTexts:
        reference = "ATM Forum PNNI 1.0 Section 5.2"


class PnniMetricsTag(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )

    if mibBuilder.loadTexts:
        description = "An index into the pnniMetricsTable. The suffix tag is used to indicate that there may be many related entries in the table further discriminated by other index terms. The distinguished value zero indicates that no metrics are associated with the described entity."


class ServiceCategory(TextualConvention, Integer32):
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
        *(("other", 1),
          ("cbr", 2),
          ("rtVbr", 3),
          ("nrtVbr", 4),
          ("abr", 5),
          ("ubr", 6))
    )

    if mibBuilder.loadTexts:
        description = "Indicates the service category."
    if mibBuilder.loadTexts:
        reference = "ATM Forum Traffic Management 4.0 Section 2"


class ClpType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("clpEqual0", 1),
          ("clpEqual0Or1", 2))
    )

    if mibBuilder.loadTexts:
        description = "Indicates the CLP type of a traffic stream."


class TnsType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(2,
              8)
        )
    )
    namedValues = NamedValues(
        *(("nationalNetworkIdentification", 2),
          ("other", 8))
    )

    if mibBuilder.loadTexts:
        description = "Indicates the type of network identification of a specified transit network."
    if mibBuilder.loadTexts:
        reference = "ATM Forum UNI Signalling 4.0 Section 2 4.5.22/Q.2931"


class TnsPlan(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              16)
        )
    )
    namedValues = NamedValues(
        *(("carrierIdentificationCode", 1),
          ("other", 16))
    )

    if mibBuilder.loadTexts:
        description = "Indicates the network identification plan of a specified transit network."
    if mibBuilder.loadTexts:
        reference = "ATM Forum UNI Signalling 4.0 Section 2 4.5.22/Q.2931"


class PnniVersion(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("unsupported", 1),
          ("version1point0", 2))
    )

    if mibBuilder.loadTexts:
        description = "Indicates a version of the PNNI protocol."
    if mibBuilder.loadTexts:
        reference = "ATM Forum PNNI 1.0 Section 5.6.1"


class PnniHelloState(TextualConvention, Integer32):
    status = "current"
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
        *(("notApplicable", 1),
          ("down", 2),
          ("attempt", 3),
          ("oneWayInside", 4),
          ("twoWayInside", 5),
          ("oneWayOutside", 6),
          ("twoWayOutside", 7),
          ("commonOutside", 8))
    )

    if mibBuilder.loadTexts:
        description = "The state of an instance of the PNNI Hello State machine."
    if mibBuilder.loadTexts:
        reference = "ATM Forum PNNI 1.0 Section 5.6.2.1.2"


# MIB Managed Objects in the order of their OIDs

_AtmForum_ObjectIdentity = ObjectIdentity
atmForum = _AtmForum_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 353)
)
_AtmForumNetworkManagement_ObjectIdentity = ObjectIdentity
atmForumNetworkManagement = _AtmForumNetworkManagement_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 353, 5)
)
_AtmfPnni_ObjectIdentity = ObjectIdentity
atmfPnni = _AtmfPnni_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 353, 5, 4)
)
_PnniMIBObjects_ObjectIdentity = ObjectIdentity
pnniMIBObjects = _PnniMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1)
)
_PnniBaseGroup_ObjectIdentity = ObjectIdentity
pnniBaseGroup = _PnniBaseGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 1)
)
_PnniHighestVersion_Type = PnniVersion
_PnniHighestVersion_Object = MibScalar
pnniHighestVersion = _PnniHighestVersion_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 1, 1),
    _PnniHighestVersion_Type()
)
pnniHighestVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniHighestVersion.setStatus("current")
if mibBuilder.loadTexts:
    pnniHighestVersion.setReference("ATM Forum PNNI 1.0 Section 5.6.1")
if mibBuilder.loadTexts:
    pnniHighestVersion.setDescription("The highest version of the PNNI protocol that the software in this switching system is capable of executing.")
_PnniLowestVersion_Type = PnniVersion
_PnniLowestVersion_Object = MibScalar
pnniLowestVersion = _PnniLowestVersion_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 1, 2),
    _PnniLowestVersion_Type()
)
pnniLowestVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniLowestVersion.setStatus("current")
if mibBuilder.loadTexts:
    pnniLowestVersion.setReference("ATM Forum PNNI 1.0 Section 5.6.1")
if mibBuilder.loadTexts:
    pnniLowestVersion.setDescription("The lowest version of the PNNI Protocol that the software in this switching system is capable of executing.")
_PnniDtlCountOriginator_Type = Counter32
_PnniDtlCountOriginator_Object = MibScalar
pnniDtlCountOriginator = _PnniDtlCountOriginator_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 1, 3),
    _PnniDtlCountOriginator_Type()
)
pnniDtlCountOriginator.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniDtlCountOriginator.setStatus("current")
if mibBuilder.loadTexts:
    pnniDtlCountOriginator.setDescription("The total number of DTL stacks that this switching system has originated as the DTLOriginator and placed into signalling messages. This includes the initial DTL stacks computed by this system as well as any alternate route (second, third choice etc.) DTL stacks computed by this switching system in response to crankbacks.")
_PnniDtlCountBorder_Type = Counter32
_PnniDtlCountBorder_Object = MibScalar
pnniDtlCountBorder = _PnniDtlCountBorder_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 1, 4),
    _PnniDtlCountBorder_Type()
)
pnniDtlCountBorder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniDtlCountBorder.setStatus("current")
if mibBuilder.loadTexts:
    pnniDtlCountBorder.setDescription("The number of partial DTL stacks that this switching system has added into signalling messages as an entry border node. This includes the initial partial DTL stacks computed by this system as well as any alternate route (second, third choice etc.) partial DTL stacks computed by this switching system in response to crankbacks.")
_PnniCrankbackCountOriginator_Type = Counter32
_PnniCrankbackCountOriginator_Object = MibScalar
pnniCrankbackCountOriginator = _PnniCrankbackCountOriginator_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 1, 5),
    _PnniCrankbackCountOriginator_Type()
)
pnniCrankbackCountOriginator.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniCrankbackCountOriginator.setStatus("current")
if mibBuilder.loadTexts:
    pnniCrankbackCountOriginator.setDescription("The count of the total number of connection setup messages including DTL stacks originated by this switching system that have cranked back to this switching system at all levels of the hierarchy.")
_PnniCrankbackCountBorder_Type = Counter32
_PnniCrankbackCountBorder_Object = MibScalar
pnniCrankbackCountBorder = _PnniCrankbackCountBorder_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 1, 6),
    _PnniCrankbackCountBorder_Type()
)
pnniCrankbackCountBorder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniCrankbackCountBorder.setStatus("current")
if mibBuilder.loadTexts:
    pnniCrankbackCountBorder.setDescription("The count of the total number of connection setup messages including DTLs added by this switching system as an entry border node that have cranked back to this switching system at all levels of the hierarchy. This count does not include Crankbacks for which this switching system was not the crankback destination, only those crankbacks that were directed to this switching system are counted here.")
_PnniAltRouteCountOriginator_Type = Counter32
_PnniAltRouteCountOriginator_Object = MibScalar
pnniAltRouteCountOriginator = _PnniAltRouteCountOriginator_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 1, 7),
    _PnniAltRouteCountOriginator_Type()
)
pnniAltRouteCountOriginator.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniAltRouteCountOriginator.setStatus("current")
if mibBuilder.loadTexts:
    pnniAltRouteCountOriginator.setDescription("The total number of alternate DTL stacks that this switching system has computed and placed into signalling messages as the DTLOriginator.")
_PnniAltRouteCountBorder_Type = Counter32
_PnniAltRouteCountBorder_Object = MibScalar
pnniAltRouteCountBorder = _PnniAltRouteCountBorder_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 1, 8),
    _PnniAltRouteCountBorder_Type()
)
pnniAltRouteCountBorder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniAltRouteCountBorder.setStatus("current")
if mibBuilder.loadTexts:
    pnniAltRouteCountBorder.setDescription("The total number of alternate partial DTL stacks that this switching system has computed and placed into signalling messages as an entry border node.")
_PnniRouteFailCountOriginator_Type = Counter32
_PnniRouteFailCountOriginator_Object = MibScalar
pnniRouteFailCountOriginator = _PnniRouteFailCountOriginator_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 1, 9),
    _PnniRouteFailCountOriginator_Type()
)
pnniRouteFailCountOriginator.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniRouteFailCountOriginator.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteFailCountOriginator.setDescription("The total number of times where the switching system failed to compute a viable DTL stack as the DTLOriginator for some call. It indicates the number of times a call was cleared from this switching system due to originator routing failure.")
_PnniRouteFailCountBorder_Type = Counter32
_PnniRouteFailCountBorder_Object = MibScalar
pnniRouteFailCountBorder = _PnniRouteFailCountBorder_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 1, 10),
    _PnniRouteFailCountBorder_Type()
)
pnniRouteFailCountBorder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniRouteFailCountBorder.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteFailCountBorder.setDescription("The total number of times where the switching system failed to compute a viable partial DTL stack as an entry border node for some call. It indicates the number of times a call was either cleared or cranked back from this switching system due to border routing failure.")
_PnniRouteFailUnreachableOriginator_Type = Counter32
_PnniRouteFailUnreachableOriginator_Object = MibScalar
pnniRouteFailUnreachableOriginator = _PnniRouteFailUnreachableOriginator_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 1, 11),
    _PnniRouteFailUnreachableOriginator_Type()
)
pnniRouteFailUnreachableOriginator.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniRouteFailUnreachableOriginator.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteFailUnreachableOriginator.setDescription("The total number of times where the switching system failed to compute a viable DTL stack as the DTLOriginator because the destination was unreachable, i.e., those calls that are cleared with cause #2 `specified transit network unreachable' or cause #3 `destination unreachable' in the cause IE.")
_PnniRouteFailUnreachableBorder_Type = Counter32
_PnniRouteFailUnreachableBorder_Object = MibScalar
pnniRouteFailUnreachableBorder = _PnniRouteFailUnreachableBorder_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 1, 12),
    _PnniRouteFailUnreachableBorder_Type()
)
pnniRouteFailUnreachableBorder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniRouteFailUnreachableBorder.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteFailUnreachableBorder.setDescription("The total number of times where the switching system failed to compute a viable partial DTL stack as an entry border node because the target of the path calculation was unreachable, i.e., those calls that are cleared or cranked back with cause #2 `specified transit network unreachable' or cause #3 `destination unreachable' in the cause IE.")
_PnniNodeTable_Object = MibTable
pnniNodeTable = _PnniNodeTable_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 2)
)
if mibBuilder.loadTexts:
    pnniNodeTable.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodeTable.setReference("ATM Forum PNNI 1.0 Annex F")
if mibBuilder.loadTexts:
    pnniNodeTable.setDescription("The pnniNodeTable collects attributes that affect the operation of a PNNI logical node. There is a single row in this table for each PNNI peer group that the managed system is expected or eligible to become a member of.")
_PnniNodeEntry_Object = MibTableRow
pnniNodeEntry = _PnniNodeEntry_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 2, 1)
)
pnniNodeEntry.setIndexNames(
    (0, "PNNI-MIB", "pnniNodeIndex"),
)
if mibBuilder.loadTexts:
    pnniNodeEntry.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodeEntry.setReference("ATM Forum PNNI 1.0 Annex F")
if mibBuilder.loadTexts:
    pnniNodeEntry.setDescription("An entry in the table, containing information about a PNNI logical node in this switching system.")
_PnniNodeIndex_Type = PnniNodeIndex
_PnniNodeIndex_Object = MibTableColumn
pnniNodeIndex = _PnniNodeIndex_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 2, 1, 1),
    _PnniNodeIndex_Type()
)
pnniNodeIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pnniNodeIndex.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodeIndex.setDescription("A value assigned to a node in this switching system that uniquely identifies it in the MIB.")


class _PnniNodeLevel_Type(PnniLevel):
    """Custom type pnniNodeLevel based on PnniLevel"""
    defaultValue = 96


_PnniNodeLevel_Type.__name__ = "PnniLevel"
_PnniNodeLevel_Object = MibTableColumn
pnniNodeLevel = _PnniNodeLevel_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 2, 1, 2),
    _PnniNodeLevel_Type()
)
pnniNodeLevel.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniNodeLevel.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodeLevel.setReference("ATM Forum PNNI 1.0 Section 5.3.1, Annex F")
if mibBuilder.loadTexts:
    pnniNodeLevel.setDescription("The level of PNNI hierarchy at which this node exists. This attribute is used to determine the default node ID and the default peer group ID for this node. This object may only be written when pnniNodeAdminStatus has the value down.")
_PnniNodeId_Type = PnniNodeId
_PnniNodeId_Object = MibTableColumn
pnniNodeId = _PnniNodeId_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 2, 1, 3),
    _PnniNodeId_Type()
)
pnniNodeId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniNodeId.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodeId.setReference("ATM Forum PNNI 1.0 Section 5.3.3, Annex F")
if mibBuilder.loadTexts:
    pnniNodeId.setDescription("The value the switching system is using to represent itself as this node. This object may only be written when pnniNodeAdminStatus has the value down. If pnniNodeLowest is true, then the default node ID takes the form defined in Section 5.3.3 for lowest level nodes, with the first octet equal to pnniNodeLevel, the second octet equal to 160, and the last 20 octets equal to pnniNodeAtmAddress. If pnniNodeLowest is false, then the default node ID takes the form defined in Section 5.3.3 for logical group nodes, with the first octet equal to pnniNodeLevel, the next fourteen octets equal to the value of pnniNodePeerGroupId for the child node whose election as PGL causes this LGN to be instantiated, the next six octets equal to the ESI of pnniNodeAtmAddress, and the last octet equal to zero.")


class _PnniNodeLowest_Type(TruthValue):
    """Custom type pnniNodeLowest based on TruthValue"""
    defaultValue = 1


_PnniNodeLowest_Type.__name__ = "TruthValue"
_PnniNodeLowest_Object = MibTableColumn
pnniNodeLowest = _PnniNodeLowest_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 2, 1, 4),
    _PnniNodeLowest_Type()
)
pnniNodeLowest.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniNodeLowest.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodeLowest.setDescription("Indicates whether this node acts as a lowest level node or whether this node is a logical group node that becomes active when one of the other nodes in this switching system becomes a peer group leader. The value 'false' must not be used with nodes that are not PGL/LGN capable. This object may only be written when pnniNodeAdminStatus has the value down.")


class _PnniNodeAdminStatus_Type(Integer32):
    """Custom type pnniNodeAdminStatus based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("up", 1),
          ("down", 2))
    )


_PnniNodeAdminStatus_Type.__name__ = "Integer32"
_PnniNodeAdminStatus_Object = MibTableColumn
pnniNodeAdminStatus = _PnniNodeAdminStatus_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 2, 1, 5),
    _PnniNodeAdminStatus_Type()
)
pnniNodeAdminStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniNodeAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodeAdminStatus.setDescription("Indicates whether the administrative status of the node is up (the node is allowed to become active) or down (the node is forced to be inactive). When pnniNodeAdminStatus is down, then pnniNodeOperStatus must also be down.")


class _PnniNodeOperStatus_Type(Integer32):
    """Custom type pnniNodeOperStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("up", 1),
          ("down", 2))
    )


_PnniNodeOperStatus_Type.__name__ = "Integer32"
_PnniNodeOperStatus_Object = MibTableColumn
pnniNodeOperStatus = _PnniNodeOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 2, 1, 6),
    _PnniNodeOperStatus_Type()
)
pnniNodeOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniNodeOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodeOperStatus.setDescription("Indicates whether the node is active or whether the node has yet to become operational. When the value is down, all state has been cleared from the node and the node is not communicating with any of its neighbor nodes.")


class _PnniNodeDomainName_Type(DisplayString):
    """Custom type pnniNodeDomainName based on DisplayString"""
    defaultValue = OctetString("")


_PnniNodeDomainName_Type.__name__ = "DisplayString"
_PnniNodeDomainName_Object = MibTableColumn
pnniNodeDomainName = _PnniNodeDomainName_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 2, 1, 7),
    _PnniNodeDomainName_Type()
)
pnniNodeDomainName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniNodeDomainName.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodeDomainName.setDescription("The name of the PNNI routing domain in which this node participates. All lowest-level PNNI nodes with the same pnniNodeDomainName are presumed to be connected.")
_PnniNodeAtmAddress_Type = PnniAtmAddr
_PnniNodeAtmAddress_Object = MibTableColumn
pnniNodeAtmAddress = _PnniNodeAtmAddress_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 2, 1, 8),
    _PnniNodeAtmAddress_Type()
)
pnniNodeAtmAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniNodeAtmAddress.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodeAtmAddress.setReference("ATM Forum PNNI 1.0 Section 5.2.2")
if mibBuilder.loadTexts:
    pnniNodeAtmAddress.setDescription("This node's ATM End System Address. Remote systems wishing to exchange PNNI protocol packets with this node should direct packets or calls to this address. This attribute may only be written when pnniNodeAdminStatus has the value down.")
_PnniNodePeerGroupId_Type = PnniPeerGroupId
_PnniNodePeerGroupId_Object = MibTableColumn
pnniNodePeerGroupId = _PnniNodePeerGroupId_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 2, 1, 9),
    _PnniNodePeerGroupId_Type()
)
pnniNodePeerGroupId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniNodePeerGroupId.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodePeerGroupId.setReference("ATM Forum PNNI 1.0 Section 5.3.2, Annex F")
if mibBuilder.loadTexts:
    pnniNodePeerGroupId.setDescription("The Peer Group Identifier of the peer group that the given node is to become a member of. The default value of this attribute has the first octet equal to pnniNodeLevel, the next pnniNodeLevel bits equal to the pnniNodeLevel bits starting from the third octet of pnniNodeId, and the remainder padded with zeros. This object may only be written when pnniNodeAdminStatus has the value down.")


class _PnniNodeRestrictedTransit_Type(TruthValue):
    """Custom type pnniNodeRestrictedTransit based on TruthValue"""
    defaultValue = 2


_PnniNodeRestrictedTransit_Type.__name__ = "TruthValue"
_PnniNodeRestrictedTransit_Object = MibTableColumn
pnniNodeRestrictedTransit = _PnniNodeRestrictedTransit_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 2, 1, 10),
    _PnniNodeRestrictedTransit_Type()
)
pnniNodeRestrictedTransit.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniNodeRestrictedTransit.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodeRestrictedTransit.setReference("ATM Forum PNNI 1.0 Section 5.8.1.2.3")
if mibBuilder.loadTexts:
    pnniNodeRestrictedTransit.setDescription("Specifies whether the node is restricted to not allowing support of SVCs transiting this node. This attribute determines the setting of the restricted transit bit in the nodal information group originated by this node.")
_PnniNodeComplexRep_Type = TruthValue
_PnniNodeComplexRep_Object = MibTableColumn
pnniNodeComplexRep = _PnniNodeComplexRep_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 2, 1, 11),
    _PnniNodeComplexRep_Type()
)
pnniNodeComplexRep.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniNodeComplexRep.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodeComplexRep.setReference("ATM Forum PNNI 1.0 Section 5.8.1.2.3")
if mibBuilder.loadTexts:
    pnniNodeComplexRep.setDescription("Specifies whether this node uses the complex node representation. A value of `true' indicates that the complex node representation is used, whereas a value of `false' indicates that the simple node representation is used. This attribute determines the setting of the nodal representation bit in the nodal information group originated by this node.")
_PnniNodeRestrictedBranching_Type = TruthValue
_PnniNodeRestrictedBranching_Object = MibTableColumn
pnniNodeRestrictedBranching = _PnniNodeRestrictedBranching_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 2, 1, 12),
    _PnniNodeRestrictedBranching_Type()
)
pnniNodeRestrictedBranching.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniNodeRestrictedBranching.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodeRestrictedBranching.setReference("ATM Forum PNNI 1.0 Section 5.8.1.2.3")
if mibBuilder.loadTexts:
    pnniNodeRestrictedBranching.setDescription("Indicates whether the node is able to support additional point-to-multipoint branches. A value of 'false' indicates that additional branches can be supported, and a value of 'true' indicates that additional branches cannot be supported. This attribute reflects the setting of the restricted branching bit in the nodal information group originated by this node.")
_PnniNodeDatabaseOverload_Type = TruthValue
_PnniNodeDatabaseOverload_Object = MibTableColumn
pnniNodeDatabaseOverload = _PnniNodeDatabaseOverload_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 2, 1, 13),
    _PnniNodeDatabaseOverload_Type()
)
pnniNodeDatabaseOverload.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniNodeDatabaseOverload.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodeDatabaseOverload.setReference("ATM Forum PNNI 1.0 Section 5.8.1.2.3")
if mibBuilder.loadTexts:
    pnniNodeDatabaseOverload.setDescription("Specifies whether the node is currently operating in topology database overload state. This attribute has the same value as the Non-transit for PGL Election bit in the nodal information group originated by this node.")
_PnniNodePtses_Type = Gauge32
_PnniNodePtses_Object = MibTableColumn
pnniNodePtses = _PnniNodePtses_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 2, 1, 14),
    _PnniNodePtses_Type()
)
pnniNodePtses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniNodePtses.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodePtses.setDescription("Gauges the total number of PTSEs currently in this node's topology database(s).")
_PnniNodeRowStatus_Type = RowStatus
_PnniNodeRowStatus_Object = MibTableColumn
pnniNodeRowStatus = _PnniNodeRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 2, 1, 15),
    _PnniNodeRowStatus_Type()
)
pnniNodeRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniNodeRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodeRowStatus.setDescription("To create, delete, activate and de-activate a Node.")
_PnniNodePglTable_Object = MibTable
pnniNodePglTable = _PnniNodePglTable_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 3)
)
if mibBuilder.loadTexts:
    pnniNodePglTable.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodePglTable.setReference("ATM Forum PNNI 1.0 Section 5.10.1")
if mibBuilder.loadTexts:
    pnniNodePglTable.setDescription("Peer group leader election information for a PNNI node in this switching system.")
_PnniNodePglEntry_Object = MibTableRow
pnniNodePglEntry = _PnniNodePglEntry_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 3, 1)
)
if mibBuilder.loadTexts:
    pnniNodePglEntry.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodePglEntry.setReference("ATM Forum PNNI 1.0 Section 5.10.1")
if mibBuilder.loadTexts:
    pnniNodePglEntry.setDescription("An entry in the table, containing PGL election information of a PNNI logical node in this switching system.")


class _PnniNodePglLeadershipPriority_Type(Integer32):
    """Custom type pnniNodePglLeadershipPriority based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 205),
    )


_PnniNodePglLeadershipPriority_Type.__name__ = "Integer32"
_PnniNodePglLeadershipPriority_Object = MibTableColumn
pnniNodePglLeadershipPriority = _PnniNodePglLeadershipPriority_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 3, 1, 1),
    _PnniNodePglLeadershipPriority_Type()
)
pnniNodePglLeadershipPriority.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniNodePglLeadershipPriority.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodePglLeadershipPriority.setReference("ATM Forum PNNI 1.0 Section 5.10.1.2")
if mibBuilder.loadTexts:
    pnniNodePglLeadershipPriority.setDescription("The Leadership priority value this node should advertise in its nodal information group for the given peer group. Only the value zero can be used with nodes that are not PGL/LGN capable. If there is no configured parent node index or no corresponding entry in the pnniNodeTable, then the advertised leadership priority is zero regardless of this value.")


class _PnniNodeCfgParentNodeIndex_Type(PnniNodeIndex):
    """Custom type pnniNodeCfgParentNodeIndex based on PnniNodeIndex"""
    defaultValue = 0


_PnniNodeCfgParentNodeIndex_Type.__name__ = "PnniNodeIndex"
_PnniNodeCfgParentNodeIndex_Object = MibTableColumn
pnniNodeCfgParentNodeIndex = _PnniNodeCfgParentNodeIndex_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 3, 1, 2),
    _PnniNodeCfgParentNodeIndex_Type()
)
pnniNodeCfgParentNodeIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniNodeCfgParentNodeIndex.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodeCfgParentNodeIndex.setReference("ATM Forum PNNI 1.0 Annex F")
if mibBuilder.loadTexts:
    pnniNodeCfgParentNodeIndex.setDescription("The local node index used to identify the node that will represent this peer group at the next higher level of hierarchy, if this node becomes peer group leader. The value 0 indicates that there is no parent node.")


class _PnniNodePglInitTime_Type(Integer32):
    """Custom type pnniNodePglInitTime based on Integer32"""
    defaultValue = 15


_PnniNodePglInitTime_Type.__name__ = "Integer32"
_PnniNodePglInitTime_Object = MibTableColumn
pnniNodePglInitTime = _PnniNodePglInitTime_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 3, 1, 3),
    _PnniNodePglInitTime_Type()
)
pnniNodePglInitTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniNodePglInitTime.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodePglInitTime.setUnits("seconds")
if mibBuilder.loadTexts:
    pnniNodePglInitTime.setReference("ATM Forum PNNI 1.0 Annex G PGLInitTime")
if mibBuilder.loadTexts:
    pnniNodePglInitTime.setDescription("The amount of time in seconds this node will delay advertising its choice of preferred PGL after having initialized operation and reached the full state with at least one neighbor in the peer group.")


class _PnniNodePglOverrideDelay_Type(Integer32):
    """Custom type pnniNodePglOverrideDelay based on Integer32"""
    defaultValue = 30


_PnniNodePglOverrideDelay_Type.__name__ = "Integer32"
_PnniNodePglOverrideDelay_Object = MibTableColumn
pnniNodePglOverrideDelay = _PnniNodePglOverrideDelay_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 3, 1, 4),
    _PnniNodePglOverrideDelay_Type()
)
pnniNodePglOverrideDelay.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniNodePglOverrideDelay.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodePglOverrideDelay.setUnits("seconds")
if mibBuilder.loadTexts:
    pnniNodePglOverrideDelay.setReference("ATM Forum PNNI 1.0 Annex G OverrideDelay")
if mibBuilder.loadTexts:
    pnniNodePglOverrideDelay.setDescription("The amount of time in seconds a node will wait for itself to be declared the preferred PGL by unanimous agreement among its peers. In the absence of unanimous agreement this will be the amount of time that will pass before this node considers a two thirds majority as sufficient agreement to declare itself peer group leader, abandoning the attempt to get unanimous agreement.")


class _PnniNodePglReelectTime_Type(Integer32):
    """Custom type pnniNodePglReelectTime based on Integer32"""
    defaultValue = 15


_PnniNodePglReelectTime_Type.__name__ = "Integer32"
_PnniNodePglReelectTime_Object = MibTableColumn
pnniNodePglReelectTime = _PnniNodePglReelectTime_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 3, 1, 5),
    _PnniNodePglReelectTime_Type()
)
pnniNodePglReelectTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniNodePglReelectTime.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodePglReelectTime.setUnits("seconds")
if mibBuilder.loadTexts:
    pnniNodePglReelectTime.setReference("ATM Forum PNNI 1.0 Annex G ReElectionInterval")
if mibBuilder.loadTexts:
    pnniNodePglReelectTime.setDescription("The amount of time in seconds after losing connectivity to the current peer group leader, that this node will wait before re-starting the process of electing a new peer group leader.")


class _PnniNodePglState_Type(Integer32):
    """Custom type pnniNodePglState based on Integer32"""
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
              10)
        )
    )
    namedValues = NamedValues(
        *(("starting", 1),
          ("awaiting", 2),
          ("awaitingFull", 3),
          ("initialDelay", 4),
          ("calculating", 5),
          ("awaitUnanimity", 6),
          ("operPgl", 7),
          ("operNotPgl", 8),
          ("hungElection", 9),
          ("awaitReElection", 10))
    )


_PnniNodePglState_Type.__name__ = "Integer32"
_PnniNodePglState_Object = MibTableColumn
pnniNodePglState = _PnniNodePglState_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 3, 1, 6),
    _PnniNodePglState_Type()
)
pnniNodePglState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniNodePglState.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodePglState.setReference("ATM Forum PNNI 1.0 Section 5.10.1.1.2")
if mibBuilder.loadTexts:
    pnniNodePglState.setDescription("Indicates the state that this node is in with respect to the Peer Group Leader election that takes place in the node's peer group. The values are enumerated in the Peer Group Leader State Machine.")
_PnniNodePreferredPgl_Type = PnniNodeId
_PnniNodePreferredPgl_Object = MibTableColumn
pnniNodePreferredPgl = _PnniNodePreferredPgl_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 3, 1, 7),
    _PnniNodePreferredPgl_Type()
)
pnniNodePreferredPgl.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniNodePreferredPgl.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodePreferredPgl.setReference("ATM Forum PNNI 1.0 Section 5.10.1.1.6")
if mibBuilder.loadTexts:
    pnniNodePreferredPgl.setDescription("The Node ID of the node which the local node believes should be or become the peer group leader. This is also the value the local node is currently advertising in the `Preferred Peer Group Leader Node ID' field of its nodal information group within the given peer group. If a Preferred PGL has not been chosen, this attribute's value is set to (all) zero(s).")
_PnniNodePeerGroupLeader_Type = PnniNodeId
_PnniNodePeerGroupLeader_Object = MibTableColumn
pnniNodePeerGroupLeader = _PnniNodePeerGroupLeader_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 3, 1, 8),
    _PnniNodePeerGroupLeader_Type()
)
pnniNodePeerGroupLeader.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniNodePeerGroupLeader.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodePeerGroupLeader.setDescription("The Node Identifier of the node which is currently operating as peer group leader of the peer group this node belongs to. If a PGL has not been elected, this attribute's value is set to (all) zero(s).")
_PnniNodePglTimeStamp_Type = TimeStamp
_PnniNodePglTimeStamp_Object = MibTableColumn
pnniNodePglTimeStamp = _PnniNodePglTimeStamp_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 3, 1, 9),
    _PnniNodePglTimeStamp_Type()
)
pnniNodePglTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniNodePglTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodePglTimeStamp.setDescription("The time at which the current Peer Group Leader established itself.")
_PnniNodeActiveParentNodeId_Type = PnniNodeId
_PnniNodeActiveParentNodeId_Object = MibTableColumn
pnniNodeActiveParentNodeId = _PnniNodeActiveParentNodeId_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 3, 1, 10),
    _PnniNodeActiveParentNodeId_Type()
)
pnniNodeActiveParentNodeId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniNodeActiveParentNodeId.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodeActiveParentNodeId.setDescription("The Node Identifier value being used by the Peer Group Leader to represent this peer group at the next higher level of the hierarchy. If this node is at the highest level of the hierarchy or if no PGL has yet been elected the PNNI Protocol Entity sets the value of this attribute to (all) zero(s).")
_PnniNodeTimerTable_Object = MibTable
pnniNodeTimerTable = _PnniNodeTimerTable_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 4)
)
if mibBuilder.loadTexts:
    pnniNodeTimerTable.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodeTimerTable.setDescription("A table of initial PNNI timer values and significant change thresholds.")
_PnniNodeTimerEntry_Object = MibTableRow
pnniNodeTimerEntry = _PnniNodeTimerEntry_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 4, 1)
)
if mibBuilder.loadTexts:
    pnniNodeTimerEntry.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodeTimerEntry.setDescription("An entry in the table, containing initial PNNI timer values and significant change thresholds of a PNNI logical node in this switching system.")


class _PnniNodePtseHolddown_Type(Integer32):
    """Custom type pnniNodePtseHolddown based on Integer32"""
    defaultValue = 10


_PnniNodePtseHolddown_Type.__name__ = "Integer32"
_PnniNodePtseHolddown_Object = MibTableColumn
pnniNodePtseHolddown = _PnniNodePtseHolddown_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 4, 1, 1),
    _PnniNodePtseHolddown_Type()
)
pnniNodePtseHolddown.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniNodePtseHolddown.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodePtseHolddown.setUnits("100 milliseconds")
if mibBuilder.loadTexts:
    pnniNodePtseHolddown.setReference("ATM Forum PNNI 1.0 Annex G MinPTSEInterval")
if mibBuilder.loadTexts:
    pnniNodePtseHolddown.setDescription("The initial value for the PTSE hold down timer that will be used by the given node to limit the rate at which it can re-originate PTSEs. It must be a positive non-zero number.")


class _PnniNodeHelloHolddown_Type(Integer32):
    """Custom type pnniNodeHelloHolddown based on Integer32"""
    defaultValue = 10


_PnniNodeHelloHolddown_Type.__name__ = "Integer32"
_PnniNodeHelloHolddown_Object = MibTableColumn
pnniNodeHelloHolddown = _PnniNodeHelloHolddown_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 4, 1, 2),
    _PnniNodeHelloHolddown_Type()
)
pnniNodeHelloHolddown.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniNodeHelloHolddown.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodeHelloHolddown.setUnits("100 milliseconds")
if mibBuilder.loadTexts:
    pnniNodeHelloHolddown.setReference("ATM Forum PNNI 1.0 Annex G MinHelloInterval")
if mibBuilder.loadTexts:
    pnniNodeHelloHolddown.setDescription("The initial value for the Hello hold down timer that will be used by the given node to limit the rate at which it sends Hellos. It must be a positive non-zero number.")


class _PnniNodeHelloInterval_Type(Integer32):
    """Custom type pnniNodeHelloInterval based on Integer32"""
    defaultValue = 15


_PnniNodeHelloInterval_Type.__name__ = "Integer32"
_PnniNodeHelloInterval_Object = MibTableColumn
pnniNodeHelloInterval = _PnniNodeHelloInterval_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 4, 1, 3),
    _PnniNodeHelloInterval_Type()
)
pnniNodeHelloInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniNodeHelloInterval.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodeHelloInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    pnniNodeHelloInterval.setReference("ATM Forum PNNI 1.0 Annex G HelloInterval")
if mibBuilder.loadTexts:
    pnniNodeHelloInterval.setDescription("The initial value for the Hello Timer. In the absence of triggered Hellos, this node will send one Hello packet on each of its ports on this interval.")


class _PnniNodeHelloInactivityFactor_Type(Integer32):
    """Custom type pnniNodeHelloInactivityFactor based on Integer32"""
    defaultValue = 5


_PnniNodeHelloInactivityFactor_Type.__name__ = "Integer32"
_PnniNodeHelloInactivityFactor_Object = MibTableColumn
pnniNodeHelloInactivityFactor = _PnniNodeHelloInactivityFactor_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 4, 1, 4),
    _PnniNodeHelloInactivityFactor_Type()
)
pnniNodeHelloInactivityFactor.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniNodeHelloInactivityFactor.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodeHelloInactivityFactor.setReference("ATM Forum PNNI 1.0 Annex G InactivityFactor")
if mibBuilder.loadTexts:
    pnniNodeHelloInactivityFactor.setDescription("The value for the Hello Inactivity factor that this node will use to determine when a neighbor has gone down.")


class _PnniNodeHlinkInact_Type(Integer32):
    """Custom type pnniNodeHlinkInact based on Integer32"""
    defaultValue = 120


_PnniNodeHlinkInact_Type.__name__ = "Integer32"
_PnniNodeHlinkInact_Object = MibTableColumn
pnniNodeHlinkInact = _PnniNodeHlinkInact_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 4, 1, 5),
    _PnniNodeHlinkInact_Type()
)
pnniNodeHlinkInact.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniNodeHlinkInact.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodeHlinkInact.setUnits("seconds")
if mibBuilder.loadTexts:
    pnniNodeHlinkInact.setReference("ATM Forum PNNI 1.0 Annex G HorizontalLinkInactivityTime")
if mibBuilder.loadTexts:
    pnniNodeHlinkInact.setDescription("The amount of time a node will continue to advertise a horizontal (logical) link for which it has not received and processed a LGN Horizontal Link information group.")


class _PnniNodePtseRefreshInterval_Type(Integer32):
    """Custom type pnniNodePtseRefreshInterval based on Integer32"""
    defaultValue = 1800


_PnniNodePtseRefreshInterval_Type.__name__ = "Integer32"
_PnniNodePtseRefreshInterval_Object = MibTableColumn
pnniNodePtseRefreshInterval = _PnniNodePtseRefreshInterval_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 4, 1, 6),
    _PnniNodePtseRefreshInterval_Type()
)
pnniNodePtseRefreshInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniNodePtseRefreshInterval.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodePtseRefreshInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    pnniNodePtseRefreshInterval.setReference("ATM Forum PNNI 1.0 Annex G PTSERefreshInterval")
if mibBuilder.loadTexts:
    pnniNodePtseRefreshInterval.setDescription("The initial value for the Refresh timer that this node will use to drive (re-)origination of PTSEs in the absence of triggered updates.")


class _PnniNodePtseLifetimeFactor_Type(Integer32):
    """Custom type pnniNodePtseLifetimeFactor based on Integer32"""
    defaultValue = 200

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(101, 1000),
    )


_PnniNodePtseLifetimeFactor_Type.__name__ = "Integer32"
_PnniNodePtseLifetimeFactor_Object = MibTableColumn
pnniNodePtseLifetimeFactor = _PnniNodePtseLifetimeFactor_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 4, 1, 7),
    _PnniNodePtseLifetimeFactor_Type()
)
pnniNodePtseLifetimeFactor.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniNodePtseLifetimeFactor.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodePtseLifetimeFactor.setUnits("percent")
if mibBuilder.loadTexts:
    pnniNodePtseLifetimeFactor.setReference("ATM Forum PNNI 1.0 Annex G PTSELifetimeFactor")
if mibBuilder.loadTexts:
    pnniNodePtseLifetimeFactor.setDescription("The value for the lifetime multiplier, expressed as a percentage. The result of multiplying the pnniNodePtseRefreshInterval attribute value by this attribute value is used as the initial lifetime that this node places into self-originated PTSEs.")


class _PnniNodeRxmtInterval_Type(Integer32):
    """Custom type pnniNodeRxmtInterval based on Integer32"""
    defaultValue = 5


_PnniNodeRxmtInterval_Type.__name__ = "Integer32"
_PnniNodeRxmtInterval_Object = MibTableColumn
pnniNodeRxmtInterval = _PnniNodeRxmtInterval_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 4, 1, 8),
    _PnniNodeRxmtInterval_Type()
)
pnniNodeRxmtInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniNodeRxmtInterval.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodeRxmtInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    pnniNodeRxmtInterval.setReference("ATM Forum PNNI 1.0 Annex G DSRxmtInterval, RequestRxmtInterval, PTSERetransmissionInterval")
if mibBuilder.loadTexts:
    pnniNodeRxmtInterval.setDescription("The period between retransmissions of unacknowledged Database Summary packets, PTSE Request packets, and PTSPs.")


class _PnniNodePeerDelayedAckInterval_Type(Integer32):
    """Custom type pnniNodePeerDelayedAckInterval based on Integer32"""
    defaultValue = 10


_PnniNodePeerDelayedAckInterval_Type.__name__ = "Integer32"
_PnniNodePeerDelayedAckInterval_Object = MibTableColumn
pnniNodePeerDelayedAckInterval = _PnniNodePeerDelayedAckInterval_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 4, 1, 9),
    _PnniNodePeerDelayedAckInterval_Type()
)
pnniNodePeerDelayedAckInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniNodePeerDelayedAckInterval.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodePeerDelayedAckInterval.setUnits("100 milliseconds")
if mibBuilder.loadTexts:
    pnniNodePeerDelayedAckInterval.setReference("ATM Forum PNNI 1.0 Annex G PeerDelayedAckInterval, Appendix G")
if mibBuilder.loadTexts:
    pnniNodePeerDelayedAckInterval.setDescription("The minimum amount of time between transmissions of delayed PTSE acknowledgement packets.")


class _PnniNodeAvcrPm_Type(Integer32):
    """Custom type pnniNodeAvcrPm based on Integer32"""
    defaultValue = 50

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 99),
    )


_PnniNodeAvcrPm_Type.__name__ = "Integer32"
_PnniNodeAvcrPm_Object = MibTableColumn
pnniNodeAvcrPm = _PnniNodeAvcrPm_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 4, 1, 10),
    _PnniNodeAvcrPm_Type()
)
pnniNodeAvcrPm.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniNodeAvcrPm.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodeAvcrPm.setUnits("percent")
if mibBuilder.loadTexts:
    pnniNodeAvcrPm.setReference("ATM Forum PNNI 1.0 Section 5.8.5.2.5.4, Annex G AvCR_PM")
if mibBuilder.loadTexts:
    pnniNodeAvcrPm.setDescription("The proportional multiplier used in the algorithms that determine significant change for AvCR parameters, expressed as a percentage.")


class _PnniNodeAvcrMt_Type(Integer32):
    """Custom type pnniNodeAvcrMt based on Integer32"""
    defaultValue = 3

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 99),
    )


_PnniNodeAvcrMt_Type.__name__ = "Integer32"
_PnniNodeAvcrMt_Object = MibTableColumn
pnniNodeAvcrMt = _PnniNodeAvcrMt_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 4, 1, 11),
    _PnniNodeAvcrMt_Type()
)
pnniNodeAvcrMt.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniNodeAvcrMt.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodeAvcrMt.setUnits("percent")
if mibBuilder.loadTexts:
    pnniNodeAvcrMt.setReference("ATM Forum PNNI 1.0 Section 5.8.5.2.5.4, Annex G AvCR_mT")
if mibBuilder.loadTexts:
    pnniNodeAvcrMt.setDescription("The minimum threshold used in the algorithms that determine significant change for AvCR parameters, expressed as a percentage.")


class _PnniNodeCdvPm_Type(Integer32):
    """Custom type pnniNodeCdvPm based on Integer32"""
    defaultValue = 25

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 99),
    )


_PnniNodeCdvPm_Type.__name__ = "Integer32"
_PnniNodeCdvPm_Object = MibTableColumn
pnniNodeCdvPm = _PnniNodeCdvPm_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 4, 1, 12),
    _PnniNodeCdvPm_Type()
)
pnniNodeCdvPm.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniNodeCdvPm.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodeCdvPm.setUnits("percent")
if mibBuilder.loadTexts:
    pnniNodeCdvPm.setReference("ATM Forum PNNI 1.0 Section 5.8.5.2.5.6, Annex G CDV_PM")
if mibBuilder.loadTexts:
    pnniNodeCdvPm.setDescription("The proportional multiplier used in the algorithms that determine significant change for CDV metrics, expressed as a percentage.")


class _PnniNodeCtdPm_Type(Integer32):
    """Custom type pnniNodeCtdPm based on Integer32"""
    defaultValue = 50

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 99),
    )


_PnniNodeCtdPm_Type.__name__ = "Integer32"
_PnniNodeCtdPm_Object = MibTableColumn
pnniNodeCtdPm = _PnniNodeCtdPm_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 4, 1, 13),
    _PnniNodeCtdPm_Type()
)
pnniNodeCtdPm.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniNodeCtdPm.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodeCtdPm.setUnits("percent")
if mibBuilder.loadTexts:
    pnniNodeCtdPm.setReference("ATM Forum PNNI 1.0 Section 5.8.5.2.5.5, Annex G maxCTD_PM")
if mibBuilder.loadTexts:
    pnniNodeCtdPm.setDescription("The proportional multiplier used in the algorithms that determine significant change for CTD metrics, expressed as a percentage.")
_PnniNodeSvccTable_Object = MibTable
pnniNodeSvccTable = _PnniNodeSvccTable_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 5)
)
if mibBuilder.loadTexts:
    pnniNodeSvccTable.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodeSvccTable.setReference("ATM Forum PNNI 1.0 Section 5.5")
if mibBuilder.loadTexts:
    pnniNodeSvccTable.setDescription("A table of variables related to SVCC-based routing control channels.")
_PnniNodeSvccEntry_Object = MibTableRow
pnniNodeSvccEntry = _PnniNodeSvccEntry_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 5, 1)
)
if mibBuilder.loadTexts:
    pnniNodeSvccEntry.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodeSvccEntry.setReference("ATM Forum PNNI 1.0 Section 5.5")
if mibBuilder.loadTexts:
    pnniNodeSvccEntry.setDescription("An entry in the table, containing SVCC-based RCC variables of a PNNI logical node in this switching system.")


class _PnniNodeSvccInitTime_Type(Integer32):
    """Custom type pnniNodeSvccInitTime based on Integer32"""
    defaultValue = 4


_PnniNodeSvccInitTime_Type.__name__ = "Integer32"
_PnniNodeSvccInitTime_Object = MibTableColumn
pnniNodeSvccInitTime = _PnniNodeSvccInitTime_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 5, 1, 1),
    _PnniNodeSvccInitTime_Type()
)
pnniNodeSvccInitTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniNodeSvccInitTime.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodeSvccInitTime.setUnits("seconds")
if mibBuilder.loadTexts:
    pnniNodeSvccInitTime.setReference("ATM Forum PNNI 1.0 Annex G InitialLGNSVCTimeout")
if mibBuilder.loadTexts:
    pnniNodeSvccInitTime.setDescription("The amount of time this node will delay initiating establishment of an SVCC to a neighbor with a numerically lower ATM address, after determining that such an SVCC should be established.")


class _PnniNodeSvccRetryTime_Type(Integer32):
    """Custom type pnniNodeSvccRetryTime based on Integer32"""
    defaultValue = 30


_PnniNodeSvccRetryTime_Type.__name__ = "Integer32"
_PnniNodeSvccRetryTime_Object = MibTableColumn
pnniNodeSvccRetryTime = _PnniNodeSvccRetryTime_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 5, 1, 2),
    _PnniNodeSvccRetryTime_Type()
)
pnniNodeSvccRetryTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniNodeSvccRetryTime.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodeSvccRetryTime.setUnits("seconds")
if mibBuilder.loadTexts:
    pnniNodeSvccRetryTime.setReference("ATM Forum PNNI 1.0 Annex G RetryLGNSVCTimeout")
if mibBuilder.loadTexts:
    pnniNodeSvccRetryTime.setDescription("The amount of time this node will delay after an apparently still necessary and viable SVCC-based RCC is unexpectedly torn down, before attempting to re-establish it.")


class _PnniNodeSvccCallingIntegrityTime_Type(Integer32):
    """Custom type pnniNodeSvccCallingIntegrityTime based on Integer32"""
    defaultValue = 35


_PnniNodeSvccCallingIntegrityTime_Type.__name__ = "Integer32"
_PnniNodeSvccCallingIntegrityTime_Object = MibTableColumn
pnniNodeSvccCallingIntegrityTime = _PnniNodeSvccCallingIntegrityTime_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 5, 1, 3),
    _PnniNodeSvccCallingIntegrityTime_Type()
)
pnniNodeSvccCallingIntegrityTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniNodeSvccCallingIntegrityTime.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodeSvccCallingIntegrityTime.setUnits("seconds")
if mibBuilder.loadTexts:
    pnniNodeSvccCallingIntegrityTime.setReference("ATM Forum PNNI 1.0 Annex G SVCCallingIntegrityTime")
if mibBuilder.loadTexts:
    pnniNodeSvccCallingIntegrityTime.setDescription("The amount of time this node will wait for an SVCC, which it has initiated establishment of as the calling party, to become fully established before giving up and tearing it down.")


class _PnniNodeSvccCalledIntegrityTime_Type(Integer32):
    """Custom type pnniNodeSvccCalledIntegrityTime based on Integer32"""
    defaultValue = 50


_PnniNodeSvccCalledIntegrityTime_Type.__name__ = "Integer32"
_PnniNodeSvccCalledIntegrityTime_Object = MibTableColumn
pnniNodeSvccCalledIntegrityTime = _PnniNodeSvccCalledIntegrityTime_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 5, 1, 4),
    _PnniNodeSvccCalledIntegrityTime_Type()
)
pnniNodeSvccCalledIntegrityTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniNodeSvccCalledIntegrityTime.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodeSvccCalledIntegrityTime.setUnits("seconds")
if mibBuilder.loadTexts:
    pnniNodeSvccCalledIntegrityTime.setReference("ATM Forum PNNI 1.0 Annex G SVCCalledIntegrityTime")
if mibBuilder.loadTexts:
    pnniNodeSvccCalledIntegrityTime.setDescription("The amount of time this node will wait for an SVCC, which it has decided to accept as the called party, to become fully established before giving up and tearing it down.")
_PnniNodeSvccTrafficDescriptorIndex_Type = AtmTrafficDescrParamIndex
_PnniNodeSvccTrafficDescriptorIndex_Object = MibTableColumn
pnniNodeSvccTrafficDescriptorIndex = _PnniNodeSvccTrafficDescriptorIndex_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 5, 1, 5),
    _PnniNodeSvccTrafficDescriptorIndex_Type()
)
pnniNodeSvccTrafficDescriptorIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniNodeSvccTrafficDescriptorIndex.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodeSvccTrafficDescriptorIndex.setReference("ATM Forum PNNI 1.0 Section 5.5.2, Annex G RCCMaximumBurstSize, RCCPeakCellRate, RCCSustainableCellRate")
if mibBuilder.loadTexts:
    pnniNodeSvccTrafficDescriptorIndex.setDescription("An index into the atmTrafficDescrParamTable defined in RFC 1695. This traffic descriptor is used when establishing switched virtual channels for use as SVCC-based RCCs to/from PNNI logical group nodes.")
_PnniScopeMappingTable_Object = MibTable
pnniScopeMappingTable = _PnniScopeMappingTable_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 6)
)
if mibBuilder.loadTexts:
    pnniScopeMappingTable.setStatus("current")
if mibBuilder.loadTexts:
    pnniScopeMappingTable.setReference("ATM Forum PNNI 1.0 Section 5.3.6")
if mibBuilder.loadTexts:
    pnniScopeMappingTable.setDescription("The pnniScopeTable contains the mappings of membership and connection scope from organizational scope values (used at UNI interfaces) to PNNI scope (i.e. in terms of PNNI routing level indicators).")
_PnniScopeMappingEntry_Object = MibTableRow
pnniScopeMappingEntry = _PnniScopeMappingEntry_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 6, 1)
)
if mibBuilder.loadTexts:
    pnniScopeMappingEntry.setStatus("current")
if mibBuilder.loadTexts:
    pnniScopeMappingEntry.setReference("ATM Forum PNNI 1.0 Section 5.3.6")
if mibBuilder.loadTexts:
    pnniScopeMappingEntry.setDescription("An entry in the table, containing scope mapping information for a PNNI logical node in this switching system.")


class _PnniScopeLocalNetwork_Type(PnniLevel):
    """Custom type pnniScopeLocalNetwork based on PnniLevel"""
    defaultValue = 96


_PnniScopeLocalNetwork_Type.__name__ = "PnniLevel"
_PnniScopeLocalNetwork_Object = MibTableColumn
pnniScopeLocalNetwork = _PnniScopeLocalNetwork_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 6, 1, 1),
    _PnniScopeLocalNetwork_Type()
)
pnniScopeLocalNetwork.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniScopeLocalNetwork.setStatus("current")
if mibBuilder.loadTexts:
    pnniScopeLocalNetwork.setDescription("The highest level of PNNI hierarchy (i.e. smallest PNNI routing level) that lies within the organizational scope value localNetwork(1).")


class _PnniScopeLocalNetworkPlusOne_Type(PnniLevel):
    """Custom type pnniScopeLocalNetworkPlusOne based on PnniLevel"""
    defaultValue = 96


_PnniScopeLocalNetworkPlusOne_Type.__name__ = "PnniLevel"
_PnniScopeLocalNetworkPlusOne_Object = MibTableColumn
pnniScopeLocalNetworkPlusOne = _PnniScopeLocalNetworkPlusOne_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 6, 1, 2),
    _PnniScopeLocalNetworkPlusOne_Type()
)
pnniScopeLocalNetworkPlusOne.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniScopeLocalNetworkPlusOne.setStatus("current")
if mibBuilder.loadTexts:
    pnniScopeLocalNetworkPlusOne.setDescription("The highest level of PNNI hierarchy (i.e. smallest PNNI routing level) that lies within the organizational scope value localNetworkPlusOne(2).")


class _PnniScopeLocalNetworkPlusTwo_Type(PnniLevel):
    """Custom type pnniScopeLocalNetworkPlusTwo based on PnniLevel"""
    defaultValue = 96


_PnniScopeLocalNetworkPlusTwo_Type.__name__ = "PnniLevel"
_PnniScopeLocalNetworkPlusTwo_Object = MibTableColumn
pnniScopeLocalNetworkPlusTwo = _PnniScopeLocalNetworkPlusTwo_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 6, 1, 3),
    _PnniScopeLocalNetworkPlusTwo_Type()
)
pnniScopeLocalNetworkPlusTwo.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniScopeLocalNetworkPlusTwo.setStatus("current")
if mibBuilder.loadTexts:
    pnniScopeLocalNetworkPlusTwo.setDescription("The highest level of PNNI hierarchy (i.e. smallest PNNI routing level) that lies within the organizational scope value localNetworkPlusTwo(3).")


class _PnniScopeSiteMinusOne_Type(PnniLevel):
    """Custom type pnniScopeSiteMinusOne based on PnniLevel"""
    defaultValue = 80


_PnniScopeSiteMinusOne_Type.__name__ = "PnniLevel"
_PnniScopeSiteMinusOne_Object = MibTableColumn
pnniScopeSiteMinusOne = _PnniScopeSiteMinusOne_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 6, 1, 4),
    _PnniScopeSiteMinusOne_Type()
)
pnniScopeSiteMinusOne.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniScopeSiteMinusOne.setStatus("current")
if mibBuilder.loadTexts:
    pnniScopeSiteMinusOne.setDescription("The highest level of PNNI hierarchy (i.e. smallest PNNI routing level) that lies within the organizational scope value siteMinusOne(4).")


class _PnniScopeIntraSite_Type(PnniLevel):
    """Custom type pnniScopeIntraSite based on PnniLevel"""
    defaultValue = 80


_PnniScopeIntraSite_Type.__name__ = "PnniLevel"
_PnniScopeIntraSite_Object = MibTableColumn
pnniScopeIntraSite = _PnniScopeIntraSite_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 6, 1, 5),
    _PnniScopeIntraSite_Type()
)
pnniScopeIntraSite.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniScopeIntraSite.setStatus("current")
if mibBuilder.loadTexts:
    pnniScopeIntraSite.setDescription("The highest level of PNNI hierarchy (i.e. smallest PNNI routing level) that lies within the organizational scope value intraSite(5).")


class _PnniScopeSitePlusOne_Type(PnniLevel):
    """Custom type pnniScopeSitePlusOne based on PnniLevel"""
    defaultValue = 72


_PnniScopeSitePlusOne_Type.__name__ = "PnniLevel"
_PnniScopeSitePlusOne_Object = MibTableColumn
pnniScopeSitePlusOne = _PnniScopeSitePlusOne_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 6, 1, 6),
    _PnniScopeSitePlusOne_Type()
)
pnniScopeSitePlusOne.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniScopeSitePlusOne.setStatus("current")
if mibBuilder.loadTexts:
    pnniScopeSitePlusOne.setDescription("The highest level of PNNI hierarchy (i.e. smallest PNNI routing level) that lies within the organizational scope value sitePlusOne(6).")


class _PnniScopeOrganizationMinusOne_Type(PnniLevel):
    """Custom type pnniScopeOrganizationMinusOne based on PnniLevel"""
    defaultValue = 72


_PnniScopeOrganizationMinusOne_Type.__name__ = "PnniLevel"
_PnniScopeOrganizationMinusOne_Object = MibTableColumn
pnniScopeOrganizationMinusOne = _PnniScopeOrganizationMinusOne_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 6, 1, 7),
    _PnniScopeOrganizationMinusOne_Type()
)
pnniScopeOrganizationMinusOne.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniScopeOrganizationMinusOne.setStatus("current")
if mibBuilder.loadTexts:
    pnniScopeOrganizationMinusOne.setDescription("The highest level of PNNI hierarchy (i.e. smallest PNNI routing level) that lies within the organizational scope value organizationMinusOne(7).")


class _PnniScopeIntraOrganization_Type(PnniLevel):
    """Custom type pnniScopeIntraOrganization based on PnniLevel"""
    defaultValue = 64


_PnniScopeIntraOrganization_Type.__name__ = "PnniLevel"
_PnniScopeIntraOrganization_Object = MibTableColumn
pnniScopeIntraOrganization = _PnniScopeIntraOrganization_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 6, 1, 8),
    _PnniScopeIntraOrganization_Type()
)
pnniScopeIntraOrganization.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniScopeIntraOrganization.setStatus("current")
if mibBuilder.loadTexts:
    pnniScopeIntraOrganization.setDescription("The highest level of PNNI hierarchy (i.e. smallest PNNI routing level) that lies within the organizational scope value intraOrganization(8).")


class _PnniScopeOrganizationPlusOne_Type(PnniLevel):
    """Custom type pnniScopeOrganizationPlusOne based on PnniLevel"""
    defaultValue = 64


_PnniScopeOrganizationPlusOne_Type.__name__ = "PnniLevel"
_PnniScopeOrganizationPlusOne_Object = MibTableColumn
pnniScopeOrganizationPlusOne = _PnniScopeOrganizationPlusOne_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 6, 1, 9),
    _PnniScopeOrganizationPlusOne_Type()
)
pnniScopeOrganizationPlusOne.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniScopeOrganizationPlusOne.setStatus("current")
if mibBuilder.loadTexts:
    pnniScopeOrganizationPlusOne.setDescription("The highest level of PNNI hierarchy (i.e. smallest PNNI routing level) that lies within the organizational scope value organizationPlusOne(9).")


class _PnniScopeCommunityMinusOne_Type(PnniLevel):
    """Custom type pnniScopeCommunityMinusOne based on PnniLevel"""
    defaultValue = 64


_PnniScopeCommunityMinusOne_Type.__name__ = "PnniLevel"
_PnniScopeCommunityMinusOne_Object = MibTableColumn
pnniScopeCommunityMinusOne = _PnniScopeCommunityMinusOne_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 6, 1, 10),
    _PnniScopeCommunityMinusOne_Type()
)
pnniScopeCommunityMinusOne.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniScopeCommunityMinusOne.setStatus("current")
if mibBuilder.loadTexts:
    pnniScopeCommunityMinusOne.setDescription("The highest level of PNNI hierarchy (i.e. smallest PNNI routing level) that lies within the organizational scope value communityMinusOne(10).")


class _PnniScopeIntraCommunity_Type(PnniLevel):
    """Custom type pnniScopeIntraCommunity based on PnniLevel"""
    defaultValue = 48


_PnniScopeIntraCommunity_Type.__name__ = "PnniLevel"
_PnniScopeIntraCommunity_Object = MibTableColumn
pnniScopeIntraCommunity = _PnniScopeIntraCommunity_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 6, 1, 11),
    _PnniScopeIntraCommunity_Type()
)
pnniScopeIntraCommunity.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniScopeIntraCommunity.setStatus("current")
if mibBuilder.loadTexts:
    pnniScopeIntraCommunity.setDescription("The highest level of PNNI hierarchy (i.e. smallest PNNI routing level) that lies within the organizational scope value intraCommunity(11).")


class _PnniScopeCommunityPlusOne_Type(PnniLevel):
    """Custom type pnniScopeCommunityPlusOne based on PnniLevel"""
    defaultValue = 48


_PnniScopeCommunityPlusOne_Type.__name__ = "PnniLevel"
_PnniScopeCommunityPlusOne_Object = MibTableColumn
pnniScopeCommunityPlusOne = _PnniScopeCommunityPlusOne_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 6, 1, 12),
    _PnniScopeCommunityPlusOne_Type()
)
pnniScopeCommunityPlusOne.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniScopeCommunityPlusOne.setStatus("current")
if mibBuilder.loadTexts:
    pnniScopeCommunityPlusOne.setDescription("The highest level of PNNI hierarchy (i.e. smallest PNNI routing level) that lies within the organizational scope value communityPlusOne(12).")


class _PnniScopeRegional_Type(PnniLevel):
    """Custom type pnniScopeRegional based on PnniLevel"""
    defaultValue = 32


_PnniScopeRegional_Type.__name__ = "PnniLevel"
_PnniScopeRegional_Object = MibTableColumn
pnniScopeRegional = _PnniScopeRegional_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 6, 1, 13),
    _PnniScopeRegional_Type()
)
pnniScopeRegional.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniScopeRegional.setStatus("current")
if mibBuilder.loadTexts:
    pnniScopeRegional.setDescription("The highest level of PNNI hierarchy (i.e. smallest PNNI routing level) that lies within the organizational scope value regional(13).")


class _PnniScopeInterRegional_Type(PnniLevel):
    """Custom type pnniScopeInterRegional based on PnniLevel"""
    defaultValue = 32


_PnniScopeInterRegional_Type.__name__ = "PnniLevel"
_PnniScopeInterRegional_Object = MibTableColumn
pnniScopeInterRegional = _PnniScopeInterRegional_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 6, 1, 14),
    _PnniScopeInterRegional_Type()
)
pnniScopeInterRegional.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniScopeInterRegional.setStatus("current")
if mibBuilder.loadTexts:
    pnniScopeInterRegional.setDescription("The highest level of PNNI hierarchy (i.e. smallest PNNI routing level) that lies within the organizational scope value interRegional(14).")


class _PnniScopeGlobal_Type(PnniLevel):
    """Custom type pnniScopeGlobal based on PnniLevel"""
    defaultValue = 0


_PnniScopeGlobal_Type.__name__ = "PnniLevel"
_PnniScopeGlobal_Object = MibTableColumn
pnniScopeGlobal = _PnniScopeGlobal_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 6, 1, 15),
    _PnniScopeGlobal_Type()
)
pnniScopeGlobal.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniScopeGlobal.setStatus("current")
if mibBuilder.loadTexts:
    pnniScopeGlobal.setDescription("The highest level of PNNI hierarchy (i.e. smallest PNNI routing level) that lies within the organizational scope value global(15).")
_PnniSummaryTable_Object = MibTable
pnniSummaryTable = _PnniSummaryTable_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 7)
)
if mibBuilder.loadTexts:
    pnniSummaryTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    pnniSummaryTable.setReference("ATM Forum PNNI 1.0 Section 5.9.2")
if mibBuilder.loadTexts:
    pnniSummaryTable.setDescription("A list of the summary address prefixes that may be advertised by the specified logical PNNI entity.")
_PnniSummaryEntry_Object = MibTableRow
pnniSummaryEntry = _PnniSummaryEntry_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 7, 1)
)
pnniSummaryEntry.setIndexNames(
    (0, "PNNI-MIB", "pnniNodeIndex"),
    (0, "PNNI-MIB", "pnniSummaryAddress"),
    (0, "PNNI-MIB", "pnniSummaryPrefixLength"),
)
if mibBuilder.loadTexts:
    pnniSummaryEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    pnniSummaryEntry.setReference("ATM Forum PNNI 1.0 Section 5.9.2")
if mibBuilder.loadTexts:
    pnniSummaryEntry.setDescription("An entry in the table, containing summary address prefix information in this switching system.")
_PnniSummaryAddress_Type = AtmAddrPrefix
_PnniSummaryAddress_Object = MibTableColumn
pnniSummaryAddress = _PnniSummaryAddress_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 7, 1, 1),
    _PnniSummaryAddress_Type()
)
pnniSummaryAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pnniSummaryAddress.setStatus("deprecated")
if mibBuilder.loadTexts:
    pnniSummaryAddress.setDescription("The ATM End System Address prefix for the summary.")
_PnniSummaryPrefixLength_Type = PnniPrefixLength
_PnniSummaryPrefixLength_Object = MibTableColumn
pnniSummaryPrefixLength = _PnniSummaryPrefixLength_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 7, 1, 2),
    _PnniSummaryPrefixLength_Type()
)
pnniSummaryPrefixLength.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pnniSummaryPrefixLength.setStatus("deprecated")
if mibBuilder.loadTexts:
    pnniSummaryPrefixLength.setDescription("The prefix length for the summary.")


class _PnniSummaryType_Type(Integer32):
    """Custom type pnniSummaryType based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("internal", 1),
          ("exterior", 2))
    )


_PnniSummaryType_Type.__name__ = "Integer32"
_PnniSummaryType_Object = MibTableColumn
pnniSummaryType = _PnniSummaryType_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 7, 1, 3),
    _PnniSummaryType_Type()
)
pnniSummaryType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniSummaryType.setStatus("deprecated")
if mibBuilder.loadTexts:
    pnniSummaryType.setDescription("The type (e.g. internal or exterior) of summary being described.")


class _PnniSummarySuppress_Type(TruthValue):
    """Custom type pnniSummarySuppress based on TruthValue"""
    defaultValue = 2


_PnniSummarySuppress_Type.__name__ = "TruthValue"
_PnniSummarySuppress_Object = MibTableColumn
pnniSummarySuppress = _PnniSummarySuppress_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 7, 1, 4),
    _PnniSummarySuppress_Type()
)
pnniSummarySuppress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniSummarySuppress.setStatus("deprecated")
if mibBuilder.loadTexts:
    pnniSummarySuppress.setDescription("Determines what is done with addresses that are being summarized by the instance. The default value (e.g. false) will indicate that the summary should propagate into the peer group. Network Management will be able to set the value of this attribute to `suppress' (e.g. true), which suppresses the summary and any reachable addresses it summarizes from being advertised into the peer group.")


class _PnniSummaryState_Type(Integer32):
    """Custom type pnniSummaryState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("advertising", 1),
          ("suppressing", 2),
          ("inactive", 3))
    )


_PnniSummaryState_Type.__name__ = "Integer32"
_PnniSummaryState_Object = MibTableColumn
pnniSummaryState = _PnniSummaryState_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 7, 1, 5),
    _PnniSummaryState_Type()
)
pnniSummaryState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniSummaryState.setStatus("deprecated")
if mibBuilder.loadTexts:
    pnniSummaryState.setDescription("Indicates whether the summary is currently being advertised by the node within the local switching system into its peer group.")
_PnniSummaryRowStatus_Type = RowStatus
_PnniSummaryRowStatus_Object = MibTableColumn
pnniSummaryRowStatus = _PnniSummaryRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 7, 1, 6),
    _PnniSummaryRowStatus_Type()
)
pnniSummaryRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniSummaryRowStatus.setStatus("deprecated")
if mibBuilder.loadTexts:
    pnniSummaryRowStatus.setDescription("To create, delete, activate and de-activate a summary.")
_PnniIfTable_Object = MibTable
pnniIfTable = _PnniIfTable_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 8)
)
if mibBuilder.loadTexts:
    pnniIfTable.setStatus("current")
if mibBuilder.loadTexts:
    pnniIfTable.setDescription("The pnniIfTable contains the attributes necessary to configure a physical interface on a switching system which is capable of being used for PNNI routing. Interfaces may represent physical connection points (i.e. copper/fiber connection points) or VPCs which have been configured for PNNI's use. Each interface is attached to a specific lowest-level node within the switching system. An ifIndex is used as the instance ID to uniquely identify the interface on the local switching system. This index has the same value as the ifIndex object defined in RFC 1573 for the same interface, since this table correlates with the ifTable in RFC 1573. One row in this table is created by the managed system for each row in the ifTable that has an ifType of atm(37) or atmLogical(80).")
_PnniIfEntry_Object = MibTableRow
pnniIfEntry = _PnniIfEntry_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 8, 1)
)
pnniIfEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    pnniIfEntry.setStatus("current")
if mibBuilder.loadTexts:
    pnniIfEntry.setDescription("An entry in the table, containing PNNI specific interface information in this switching system.")


class _PnniIfNodeIndex_Type(PnniNodeIndex):
    """Custom type pnniIfNodeIndex based on PnniNodeIndex"""
    defaultValue = 1

    subtypeSpec = PnniNodeIndex.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_PnniIfNodeIndex_Type.__name__ = "PnniNodeIndex"
_PnniIfNodeIndex_Object = MibTableColumn
pnniIfNodeIndex = _PnniIfNodeIndex_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 8, 1, 1),
    _PnniIfNodeIndex_Type()
)
pnniIfNodeIndex.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    pnniIfNodeIndex.setStatus("current")
if mibBuilder.loadTexts:
    pnniIfNodeIndex.setDescription("Identifies the node within the switching system that the interface is directly attached to. The value zero is not a valid value.")
_PnniIfPortId_Type = PnniPortId
_PnniIfPortId_Object = MibTableColumn
pnniIfPortId = _PnniIfPortId_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 8, 1, 2),
    _PnniIfPortId_Type()
)
pnniIfPortId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniIfPortId.setStatus("current")
if mibBuilder.loadTexts:
    pnniIfPortId.setReference("ATM Forum PNNI 1.0 Section 5.3.4")
if mibBuilder.loadTexts:
    pnniIfPortId.setDescription("The Port Identifier of the port as selected by the PNNI protocol entity for the given interface. This value has meaning only within the context of the node to which the port is attached. The distinguished value zero indicates that no PNNI Port Identifier has been assigned for this interface (for example, this value may be used when the interface is not running PNNI).")


class _PnniIfAggrToken_Type(PnniAggrToken):
    """Custom type pnniIfAggrToken based on PnniAggrToken"""
    defaultValue = 0


_PnniIfAggrToken_Type.__name__ = "PnniAggrToken"
_PnniIfAggrToken_Object = MibTableColumn
pnniIfAggrToken = _PnniIfAggrToken_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 8, 1, 3),
    _PnniIfAggrToken_Type()
)
pnniIfAggrToken.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    pnniIfAggrToken.setStatus("current")
if mibBuilder.loadTexts:
    pnniIfAggrToken.setReference("ATM Forum PNNI 1.0 Sections 5.3.5, 5.10.3.1")
if mibBuilder.loadTexts:
    pnniIfAggrToken.setDescription("The configured aggregation token for this interface. The aggregation token controls what other links the link associated with this interface will be aggregated together with.")
_PnniIfVPCapability_Type = TruthValue
_PnniIfVPCapability_Object = MibTableColumn
pnniIfVPCapability = _PnniIfVPCapability_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 8, 1, 4),
    _PnniIfVPCapability_Type()
)
pnniIfVPCapability.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    pnniIfVPCapability.setStatus("current")
if mibBuilder.loadTexts:
    pnniIfVPCapability.setReference("ATM Forum PNNI 1.0 Section 5.14.9.1 Table 5-34")
if mibBuilder.loadTexts:
    pnniIfVPCapability.setDescription("Indicates whether the interface is capable of having VPCs established within it or not. This object may only have the value `true' for physical ATM interfaces, i.e. those with an ifType of atm(37).")


class _PnniIfAdmWeightCbr_Type(Unsigned32):
    """Custom type pnniIfAdmWeightCbr based on Unsigned32"""
    defaultValue = 5040

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 16777215),
    )


_PnniIfAdmWeightCbr_Type.__name__ = "Unsigned32"
_PnniIfAdmWeightCbr_Object = MibTableColumn
pnniIfAdmWeightCbr = _PnniIfAdmWeightCbr_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 8, 1, 5),
    _PnniIfAdmWeightCbr_Type()
)
pnniIfAdmWeightCbr.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    pnniIfAdmWeightCbr.setStatus("current")
if mibBuilder.loadTexts:
    pnniIfAdmWeightCbr.setReference("ATM Forum PNNI 1.0 Section 5.8.1.1.3.4")
if mibBuilder.loadTexts:
    pnniIfAdmWeightCbr.setDescription("The administrative weight of this interface for the constant bit rate service category.")


class _PnniIfAdmWeightRtVbr_Type(Unsigned32):
    """Custom type pnniIfAdmWeightRtVbr based on Unsigned32"""
    defaultValue = 5040

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 16777215),
    )


_PnniIfAdmWeightRtVbr_Type.__name__ = "Unsigned32"
_PnniIfAdmWeightRtVbr_Object = MibTableColumn
pnniIfAdmWeightRtVbr = _PnniIfAdmWeightRtVbr_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 8, 1, 6),
    _PnniIfAdmWeightRtVbr_Type()
)
pnniIfAdmWeightRtVbr.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    pnniIfAdmWeightRtVbr.setStatus("current")
if mibBuilder.loadTexts:
    pnniIfAdmWeightRtVbr.setReference("ATM Forum PNNI 1.0 Section 5.8.1.1.3.4")
if mibBuilder.loadTexts:
    pnniIfAdmWeightRtVbr.setDescription("The administrative weight of this interface for the real-time variable bit rate service category.")


class _PnniIfAdmWeightNrtVbr_Type(Unsigned32):
    """Custom type pnniIfAdmWeightNrtVbr based on Unsigned32"""
    defaultValue = 5040

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 16777215),
    )


_PnniIfAdmWeightNrtVbr_Type.__name__ = "Unsigned32"
_PnniIfAdmWeightNrtVbr_Object = MibTableColumn
pnniIfAdmWeightNrtVbr = _PnniIfAdmWeightNrtVbr_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 8, 1, 7),
    _PnniIfAdmWeightNrtVbr_Type()
)
pnniIfAdmWeightNrtVbr.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    pnniIfAdmWeightNrtVbr.setStatus("current")
if mibBuilder.loadTexts:
    pnniIfAdmWeightNrtVbr.setReference("ATM Forum PNNI 1.0 Section 5.8.1.1.3.4")
if mibBuilder.loadTexts:
    pnniIfAdmWeightNrtVbr.setDescription("The administrative weight of this interface for the non-real-time variable bit rate service category.")


class _PnniIfAdmWeightAbr_Type(Unsigned32):
    """Custom type pnniIfAdmWeightAbr based on Unsigned32"""
    defaultValue = 5040

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 16777215),
    )


_PnniIfAdmWeightAbr_Type.__name__ = "Unsigned32"
_PnniIfAdmWeightAbr_Object = MibTableColumn
pnniIfAdmWeightAbr = _PnniIfAdmWeightAbr_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 8, 1, 8),
    _PnniIfAdmWeightAbr_Type()
)
pnniIfAdmWeightAbr.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    pnniIfAdmWeightAbr.setStatus("current")
if mibBuilder.loadTexts:
    pnniIfAdmWeightAbr.setReference("ATM Forum PNNI 1.0 Section 5.8.1.1.3.4")
if mibBuilder.loadTexts:
    pnniIfAdmWeightAbr.setDescription("The administrative weight of this interface for the available bit rate service category.")


class _PnniIfAdmWeightUbr_Type(Unsigned32):
    """Custom type pnniIfAdmWeightUbr based on Unsigned32"""
    defaultValue = 5040

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 16777215),
    )


_PnniIfAdmWeightUbr_Type.__name__ = "Unsigned32"
_PnniIfAdmWeightUbr_Object = MibTableColumn
pnniIfAdmWeightUbr = _PnniIfAdmWeightUbr_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 8, 1, 9),
    _PnniIfAdmWeightUbr_Type()
)
pnniIfAdmWeightUbr.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    pnniIfAdmWeightUbr.setStatus("current")
if mibBuilder.loadTexts:
    pnniIfAdmWeightUbr.setReference("ATM Forum PNNI 1.0 Section 5.8.1.1.3.4")
if mibBuilder.loadTexts:
    pnniIfAdmWeightUbr.setDescription("The administrative weight of this interface for the unspecified bit rate service category.")
_PnniIfRccServiceCategory_Type = ServiceCategory
_PnniIfRccServiceCategory_Object = MibTableColumn
pnniIfRccServiceCategory = _PnniIfRccServiceCategory_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 8, 1, 10),
    _PnniIfRccServiceCategory_Type()
)
pnniIfRccServiceCategory.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    pnniIfRccServiceCategory.setStatus("current")
if mibBuilder.loadTexts:
    pnniIfRccServiceCategory.setReference("ATM Forum PNNI 1.0 Sections 5.5.2, 5.5.3")
if mibBuilder.loadTexts:
    pnniIfRccServiceCategory.setDescription("The service category used for the PNNI routing control channel (VCI=18) on this interface.")
_PnniIfRccTrafficDescrIndex_Type = AtmTrafficDescrParamIndex
_PnniIfRccTrafficDescrIndex_Object = MibTableColumn
pnniIfRccTrafficDescrIndex = _PnniIfRccTrafficDescrIndex_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 8, 1, 11),
    _PnniIfRccTrafficDescrIndex_Type()
)
pnniIfRccTrafficDescrIndex.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    pnniIfRccTrafficDescrIndex.setStatus("current")
if mibBuilder.loadTexts:
    pnniIfRccTrafficDescrIndex.setReference("ATM Forum PNNI 1.0 Sections 5.5.2, 5.5.3, Annex G RCCMaximumBurstSize, RCCPeakCellRate, RCCSustainableCellRate")
if mibBuilder.loadTexts:
    pnniIfRccTrafficDescrIndex.setDescription("The traffic descriptor index referring to the entry in the atmTrafficDescrParamTable defined in RFC 1695 that specifies the traffic allocation for the PNNI routing control channel (VCI=18) on this interface.")
_PnniLinkTable_Object = MibTable
pnniLinkTable = _PnniLinkTable_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 9)
)
if mibBuilder.loadTexts:
    pnniLinkTable.setStatus("current")
if mibBuilder.loadTexts:
    pnniLinkTable.setReference("ATM Forum PNNI 1.0 Section 5.6")
if mibBuilder.loadTexts:
    pnniLinkTable.setDescription("This table contains the attributes necessary to describe the operation of logical links attached to the local switching system and the relationship with the neighbor nodes on the other end of the links. Links are attached to a specific node within the switching system. A concatenation of the Node Index of the node within the local switching system and the port ID are used as the instance ID to uniquely identify the link. Links may represent horizontal links between lowest level neighboring peers, outside links, uplinks, or horizontal links to/from LGNs. The entire pnniLink object is read-only, reflecting the fact that this information is discovered dynamically by the PNNI protocol rather than configured.")
_PnniLinkEntry_Object = MibTableRow
pnniLinkEntry = _PnniLinkEntry_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 9, 1)
)
pnniLinkEntry.setIndexNames(
    (0, "PNNI-MIB", "pnniNodeIndex"),
    (0, "PNNI-MIB", "pnniLinkPortId"),
)
if mibBuilder.loadTexts:
    pnniLinkEntry.setStatus("current")
if mibBuilder.loadTexts:
    pnniLinkEntry.setReference("ATM Forum PNNI 1.0 Section 5.6")
if mibBuilder.loadTexts:
    pnniLinkEntry.setDescription("An entry in the table, containing information about a link attached to a PNNI logical node in this switching system.")
_PnniLinkPortId_Type = PnniPortId
_PnniLinkPortId_Object = MibTableColumn
pnniLinkPortId = _PnniLinkPortId_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 9, 1, 1),
    _PnniLinkPortId_Type()
)
pnniLinkPortId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pnniLinkPortId.setStatus("current")
if mibBuilder.loadTexts:
    pnniLinkPortId.setDescription("The Port Identifier of the link as selected by the local node. This value has meaning only within the context of the node to which the port is attached.")


class _PnniLinkType_Type(Integer32):
    """Custom type pnniLinkType based on Integer32"""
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
        *(("unknown", 1),
          ("lowestLevelHorizontalLink", 2),
          ("horizontalLinkToFromLgn", 3),
          ("lowestLevelOutsideLink", 4),
          ("uplink", 5),
          ("outsideLinkAndUplink", 6))
    )


_PnniLinkType_Type.__name__ = "Integer32"
_PnniLinkType_Object = MibTableColumn
pnniLinkType = _PnniLinkType_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 9, 1, 2),
    _PnniLinkType_Type()
)
pnniLinkType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniLinkType.setStatus("current")
if mibBuilder.loadTexts:
    pnniLinkType.setDescription("Indicates the type of link being described.")
_PnniLinkVersion_Type = PnniVersion
_PnniLinkVersion_Object = MibTableColumn
pnniLinkVersion = _PnniLinkVersion_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 9, 1, 3),
    _PnniLinkVersion_Type()
)
pnniLinkVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniLinkVersion.setStatus("current")
if mibBuilder.loadTexts:
    pnniLinkVersion.setDescription("For horizontal and outside links between lowest-level nodes and for links of unknown type, this attribute indicates the version of PNNI routing protocol used to exchange information over this link. If communication with the neighbor node has not yet been established, then the Version is set to `unknown'. For uplinks (where the port ID is not also used for the underlying outside link) or links to/from LGNs, the Version is set to `unknown'.")
_PnniLinkHelloState_Type = PnniHelloState
_PnniLinkHelloState_Object = MibTableColumn
pnniLinkHelloState = _PnniLinkHelloState_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 9, 1, 4),
    _PnniLinkHelloState_Type()
)
pnniLinkHelloState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniLinkHelloState.setStatus("current")
if mibBuilder.loadTexts:
    pnniLinkHelloState.setReference("ATM Forum PNNI 1.0 Section 5.6.2.1.2")
if mibBuilder.loadTexts:
    pnniLinkHelloState.setDescription("For horizontal and outside links between lowest-level nodes and for links of unknown type, this attribute indicates the state of the Hello protocol exchange over this link. For links to/from LGNs, this attribute indicates the state of the corresponding LGN Horizontal Link Hello State Machine. For uplinks (where the port ID is not also used for the underlying outside link), this attribute is set to notApplicable.")
_PnniLinkRemoteNodeId_Type = PnniNodeId
_PnniLinkRemoteNodeId_Object = MibTableColumn
pnniLinkRemoteNodeId = _PnniLinkRemoteNodeId_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 9, 1, 5),
    _PnniLinkRemoteNodeId_Type()
)
pnniLinkRemoteNodeId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniLinkRemoteNodeId.setStatus("current")
if mibBuilder.loadTexts:
    pnniLinkRemoteNodeId.setDescription("Indicates the node identifier of the remote (neighboring) node on the other end of the link. If the pnniLinkType is `outside link and uplink', this is the node identifier of the lowest-level neighbor node on the other end of the outside link. If the remote node ID is unknown or if the pnniLinkType is `uplink', this attribute is set to all zeros.")
_PnniLinkRemotePortId_Type = PnniPortId
_PnniLinkRemotePortId_Object = MibTableColumn
pnniLinkRemotePortId = _PnniLinkRemotePortId_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 9, 1, 6),
    _PnniLinkRemotePortId_Type()
)
pnniLinkRemotePortId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniLinkRemotePortId.setStatus("current")
if mibBuilder.loadTexts:
    pnniLinkRemotePortId.setDescription("Indicates the port identifier of the port at the remote end of the link as assigned by the remote node. If the pnniLinkType is `outside link and uplink', this is the port identifier assigned by the lowest-level neighbor node to identify the outside link. If the remote port ID is unknown or if the pnniLinkType is `uplink', this attribute is set to zero.")
_PnniLinkDerivedAggrToken_Type = PnniAggrToken
_PnniLinkDerivedAggrToken_Object = MibTableColumn
pnniLinkDerivedAggrToken = _PnniLinkDerivedAggrToken_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 9, 1, 7),
    _PnniLinkDerivedAggrToken_Type()
)
pnniLinkDerivedAggrToken.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniLinkDerivedAggrToken.setStatus("current")
if mibBuilder.loadTexts:
    pnniLinkDerivedAggrToken.setReference("ATM Forum PNNI 1.0 Section 5.10.3.1")
if mibBuilder.loadTexts:
    pnniLinkDerivedAggrToken.setDescription("Indicates the derived aggregation token value used on this link. For horizontal links between lowest-level nodes and when the link type is not yet known, this attribute takes the value of zero.")
_PnniLinkUpnodeId_Type = PnniNodeId
_PnniLinkUpnodeId_Object = MibTableColumn
pnniLinkUpnodeId = _PnniLinkUpnodeId_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 9, 1, 8),
    _PnniLinkUpnodeId_Type()
)
pnniLinkUpnodeId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniLinkUpnodeId.setStatus("current")
if mibBuilder.loadTexts:
    pnniLinkUpnodeId.setDescription("For outside links and uplinks, this attribute contains the Node Identifier of the upnode (the neighbor node's identity at the level of the common peer group). When the upnode has not yet been identified, this attribute is set to zero. For horizontal links or when the link type is not yet known, this attribute is set to zero.")
_PnniLinkUpnodeAtmAddress_Type = PnniAtmAddr
_PnniLinkUpnodeAtmAddress_Object = MibTableColumn
pnniLinkUpnodeAtmAddress = _PnniLinkUpnodeAtmAddress_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 9, 1, 9),
    _PnniLinkUpnodeAtmAddress_Type()
)
pnniLinkUpnodeAtmAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniLinkUpnodeAtmAddress.setStatus("current")
if mibBuilder.loadTexts:
    pnniLinkUpnodeAtmAddress.setDescription("For outside links and uplinks, this attribute contains the ATM End System Address used to establish connections to the upnode. When the upnode has not yet been identified, this attribute is set to zero. For horizontal links or when the link type is not yet known, this attribute is set to zero.")
_PnniLinkCommonPeerGroupId_Type = PnniPeerGroupId
_PnniLinkCommonPeerGroupId_Object = MibTableColumn
pnniLinkCommonPeerGroupId = _PnniLinkCommonPeerGroupId_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 9, 1, 10),
    _PnniLinkCommonPeerGroupId_Type()
)
pnniLinkCommonPeerGroupId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniLinkCommonPeerGroupId.setStatus("current")
if mibBuilder.loadTexts:
    pnniLinkCommonPeerGroupId.setDescription("For outside links and uplinks, this attribute contains the peer group identifier of the lowest level common Peer Group in the ancestry of the neighboring node and the node within the local switching system. The value of this attribute takes on a value determined by the Hello exchange of hierarchical information that occurs between the two lowest-level border nodes. When the common peer group has not yet been identified, this attribute is set to zero. For horizontal links or when the link type is not yet known, this attribute is set to all zeros.")
_PnniLinkIfIndex_Type = InterfaceIndex
_PnniLinkIfIndex_Object = MibTableColumn
pnniLinkIfIndex = _PnniLinkIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 9, 1, 11),
    _PnniLinkIfIndex_Type()
)
pnniLinkIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniLinkIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    pnniLinkIfIndex.setDescription("For horizontal and outside links between lowest-level nodes and for links of unknown type, this attribute identifies the interface to which the logical link corresponds. For all other cases, the value of this object is zero.")
_PnniLinkSvccRccIndex_Type = PnniSvccRccIndex
_PnniLinkSvccRccIndex_Object = MibTableColumn
pnniLinkSvccRccIndex = _PnniLinkSvccRccIndex_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 9, 1, 12),
    _PnniLinkSvccRccIndex_Type()
)
pnniLinkSvccRccIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniLinkSvccRccIndex.setStatus("current")
if mibBuilder.loadTexts:
    pnniLinkSvccRccIndex.setDescription("For horizontal links to/from LGNs, this attribute identifies the SVCC-based RCC used to exchange information with the neighboring peer logical group node. If the pnniLinkType is not `horizontal link to/from LGN', this attribute shall take the value of zero.")
_PnniLinkRcvHellos_Type = Counter32
_PnniLinkRcvHellos_Object = MibTableColumn
pnniLinkRcvHellos = _PnniLinkRcvHellos_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 9, 1, 13),
    _PnniLinkRcvHellos_Type()
)
pnniLinkRcvHellos.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniLinkRcvHellos.setStatus("current")
if mibBuilder.loadTexts:
    pnniLinkRcvHellos.setDescription("For horizontal and outside links between lowest-level nodes and for links of unknown type, this attribute contains a count of the number of Hello Packets received over this link. If the pnniLinkType is `horizontal link to/from LGN' or `uplink', this attribute is set to zero.")
_PnniLinkXmtHellos_Type = Counter32
_PnniLinkXmtHellos_Object = MibTableColumn
pnniLinkXmtHellos = _PnniLinkXmtHellos_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 9, 1, 14),
    _PnniLinkXmtHellos_Type()
)
pnniLinkXmtHellos.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniLinkXmtHellos.setStatus("current")
if mibBuilder.loadTexts:
    pnniLinkXmtHellos.setDescription("For horizontal and outside links between lowest-level nodes and for links of unknown type, this attribute contains a count of the number of Hello Packets transmitted over this link. If the pnniLinkType is `horizontal link to/from LGN' or `uplink', this attribute is set to zero.")
_PnniNbrPeerTable_Object = MibTable
pnniNbrPeerTable = _PnniNbrPeerTable_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 10)
)
if mibBuilder.loadTexts:
    pnniNbrPeerTable.setStatus("current")
if mibBuilder.loadTexts:
    pnniNbrPeerTable.setReference("ATM Forum PNNI 1.0 Sections 5.7, 5.8")
if mibBuilder.loadTexts:
    pnniNbrPeerTable.setDescription("The pnniNbrPeer Object contains all the attributes necessary to describe the relationship a node in this switching system has with a neighboring node within the same peer group. A concatenation of the Node Identifier of the node within the local switching system and the neighboring peer's Node Identifier is used to form the instance ID for this object. The entire pnniNbrPeer object is read-only, reflecting the fact that neighboring peers are discovered dynamically by the PNNI protocol rather than configured.")
_PnniNbrPeerEntry_Object = MibTableRow
pnniNbrPeerEntry = _PnniNbrPeerEntry_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 10, 1)
)
pnniNbrPeerEntry.setIndexNames(
    (0, "PNNI-MIB", "pnniNodeIndex"),
    (0, "PNNI-MIB", "pnniNbrPeerRemoteNodeId"),
)
if mibBuilder.loadTexts:
    pnniNbrPeerEntry.setStatus("current")
if mibBuilder.loadTexts:
    pnniNbrPeerEntry.setReference("ATM Forum PNNI 1.0 Sections 5.7, 5.8")
if mibBuilder.loadTexts:
    pnniNbrPeerEntry.setDescription("An entry in the table, containing information about this node's relationship with a neighboring peer node.")
_PnniNbrPeerRemoteNodeId_Type = PnniNodeId
_PnniNbrPeerRemoteNodeId_Object = MibTableColumn
pnniNbrPeerRemoteNodeId = _PnniNbrPeerRemoteNodeId_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 10, 1, 1),
    _PnniNbrPeerRemoteNodeId_Type()
)
pnniNbrPeerRemoteNodeId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pnniNbrPeerRemoteNodeId.setStatus("current")
if mibBuilder.loadTexts:
    pnniNbrPeerRemoteNodeId.setDescription("The Node Identifier of the neighboring peer node.")


class _PnniNbrPeerState_Type(Integer32):
    """Custom type pnniNbrPeerState based on Integer32"""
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
        *(("npdown", 1),
          ("negotiating", 2),
          ("exchanging", 3),
          ("loading", 4),
          ("full", 5))
    )


_PnniNbrPeerState_Type.__name__ = "Integer32"
_PnniNbrPeerState_Object = MibTableColumn
pnniNbrPeerState = _PnniNbrPeerState_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 10, 1, 2),
    _PnniNbrPeerState_Type()
)
pnniNbrPeerState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniNbrPeerState.setStatus("current")
if mibBuilder.loadTexts:
    pnniNbrPeerState.setReference("ATM Forum PNNI 1.0 Section 5.7.2")
if mibBuilder.loadTexts:
    pnniNbrPeerState.setDescription("Indicates the state of this node's Neighboring Peer State Machine associated with pnniNbrPeerRemoteNodeId.")
_PnniNbrPeerSvccRccIndex_Type = PnniSvccRccIndex
_PnniNbrPeerSvccRccIndex_Object = MibTableColumn
pnniNbrPeerSvccRccIndex = _PnniNbrPeerSvccRccIndex_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 10, 1, 3),
    _PnniNbrPeerSvccRccIndex_Type()
)
pnniNbrPeerSvccRccIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniNbrPeerSvccRccIndex.setStatus("current")
if mibBuilder.loadTexts:
    pnniNbrPeerSvccRccIndex.setDescription("Identifies the SVCC-based RCC being used to communicate with the neighboring peer if one exists. If both the local node and the neighboring peer node are lowest-level nodes, this attribute is set to zero.")
_PnniNbrPeerPortCount_Type = Gauge32
_PnniNbrPeerPortCount_Object = MibTableColumn
pnniNbrPeerPortCount = _PnniNbrPeerPortCount_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 10, 1, 4),
    _PnniNbrPeerPortCount_Type()
)
pnniNbrPeerPortCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniNbrPeerPortCount.setStatus("current")
if mibBuilder.loadTexts:
    pnniNbrPeerPortCount.setDescription("A count of the total number of ports that connect to the neighboring peer. If the neighboring peer only communicates via an SVCC-based RCC, the value of this attribute is set to zero. Otherwise it is set to the total number of ports to the neighboring peer in the Hello state 2-WayInside.")
_PnniNbrPeerRcvDbSums_Type = Counter32
_PnniNbrPeerRcvDbSums_Object = MibTableColumn
pnniNbrPeerRcvDbSums = _PnniNbrPeerRcvDbSums_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 10, 1, 5),
    _PnniNbrPeerRcvDbSums_Type()
)
pnniNbrPeerRcvDbSums.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniNbrPeerRcvDbSums.setStatus("current")
if mibBuilder.loadTexts:
    pnniNbrPeerRcvDbSums.setDescription("A count of the number of Database Summary Packets received from the neighboring peer.")
_PnniNbrPeerXmtDbSums_Type = Counter32
_PnniNbrPeerXmtDbSums_Object = MibTableColumn
pnniNbrPeerXmtDbSums = _PnniNbrPeerXmtDbSums_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 10, 1, 6),
    _PnniNbrPeerXmtDbSums_Type()
)
pnniNbrPeerXmtDbSums.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniNbrPeerXmtDbSums.setStatus("current")
if mibBuilder.loadTexts:
    pnniNbrPeerXmtDbSums.setDescription("A count of the number of Database Summary Packets transmitted to the neighboring peer.")
_PnniNbrPeerRcvPtsps_Type = Counter32
_PnniNbrPeerRcvPtsps_Object = MibTableColumn
pnniNbrPeerRcvPtsps = _PnniNbrPeerRcvPtsps_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 10, 1, 7),
    _PnniNbrPeerRcvPtsps_Type()
)
pnniNbrPeerRcvPtsps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniNbrPeerRcvPtsps.setStatus("current")
if mibBuilder.loadTexts:
    pnniNbrPeerRcvPtsps.setDescription("A count of the number of PTSPs received from the neighboring peer.")
_PnniNbrPeerXmtPtsps_Type = Counter32
_PnniNbrPeerXmtPtsps_Object = MibTableColumn
pnniNbrPeerXmtPtsps = _PnniNbrPeerXmtPtsps_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 10, 1, 8),
    _PnniNbrPeerXmtPtsps_Type()
)
pnniNbrPeerXmtPtsps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniNbrPeerXmtPtsps.setStatus("current")
if mibBuilder.loadTexts:
    pnniNbrPeerXmtPtsps.setDescription("A count of the number of PTSPs (re)transmitted to the neighboring peer.")
_PnniNbrPeerRcvPtseReqs_Type = Counter32
_PnniNbrPeerRcvPtseReqs_Object = MibTableColumn
pnniNbrPeerRcvPtseReqs = _PnniNbrPeerRcvPtseReqs_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 10, 1, 9),
    _PnniNbrPeerRcvPtseReqs_Type()
)
pnniNbrPeerRcvPtseReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniNbrPeerRcvPtseReqs.setStatus("current")
if mibBuilder.loadTexts:
    pnniNbrPeerRcvPtseReqs.setDescription("A count of the number of PTSE Request packets received from the neighboring peer.")
_PnniNbrPeerXmtPtseReqs_Type = Counter32
_PnniNbrPeerXmtPtseReqs_Object = MibTableColumn
pnniNbrPeerXmtPtseReqs = _PnniNbrPeerXmtPtseReqs_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 10, 1, 10),
    _PnniNbrPeerXmtPtseReqs_Type()
)
pnniNbrPeerXmtPtseReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniNbrPeerXmtPtseReqs.setStatus("current")
if mibBuilder.loadTexts:
    pnniNbrPeerXmtPtseReqs.setDescription("A count of the number of PTSE Request packets transmitted to the neighboring peer.")
_PnniNbrPeerRcvPtseAcks_Type = Counter32
_PnniNbrPeerRcvPtseAcks_Object = MibTableColumn
pnniNbrPeerRcvPtseAcks = _PnniNbrPeerRcvPtseAcks_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 10, 1, 11),
    _PnniNbrPeerRcvPtseAcks_Type()
)
pnniNbrPeerRcvPtseAcks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniNbrPeerRcvPtseAcks.setStatus("current")
if mibBuilder.loadTexts:
    pnniNbrPeerRcvPtseAcks.setDescription("A count of the number of PTSE Ack packets received from the neighboring peer.")
_PnniNbrPeerXmtPtseAcks_Type = Counter32
_PnniNbrPeerXmtPtseAcks_Object = MibTableColumn
pnniNbrPeerXmtPtseAcks = _PnniNbrPeerXmtPtseAcks_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 10, 1, 12),
    _PnniNbrPeerXmtPtseAcks_Type()
)
pnniNbrPeerXmtPtseAcks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniNbrPeerXmtPtseAcks.setStatus("current")
if mibBuilder.loadTexts:
    pnniNbrPeerXmtPtseAcks.setDescription("A count of the number of PTSE Ack packets transmitted to the neighboring peer.")
_PnniNbrPeerPortTable_Object = MibTable
pnniNbrPeerPortTable = _PnniNbrPeerPortTable_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 11)
)
if mibBuilder.loadTexts:
    pnniNbrPeerPortTable.setStatus("current")
if mibBuilder.loadTexts:
    pnniNbrPeerPortTable.setReference("ATM Forum PNNI 1.0 Section 5.7.1 Port ID List")
if mibBuilder.loadTexts:
    pnniNbrPeerPortTable.setDescription("A table of all ports in Hello state 2-Way Inside to a given neighboring peer node. A concatenation of the Node Index of the node within the local switching system, the neighbor's Node Identifier and the Interface Index of the port being described forms the instance ID for this object. This object is only used for lowest-level nodes.")
_PnniNbrPeerPortEntry_Object = MibTableRow
pnniNbrPeerPortEntry = _PnniNbrPeerPortEntry_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 11, 1)
)
pnniNbrPeerPortEntry.setIndexNames(
    (0, "PNNI-MIB", "pnniNodeIndex"),
    (0, "PNNI-MIB", "pnniNbrPeerRemoteNodeId"),
    (0, "PNNI-MIB", "pnniNbrPeerPortId"),
)
if mibBuilder.loadTexts:
    pnniNbrPeerPortEntry.setStatus("current")
if mibBuilder.loadTexts:
    pnniNbrPeerPortEntry.setDescription("An entry in the table, containing information about a port in the Hello state 2-Way Inside from a PNNI logical node in this switching system to a neighboring peer node.")
_PnniNbrPeerPortId_Type = PnniPortId
_PnniNbrPeerPortId_Object = MibTableColumn
pnniNbrPeerPortId = _PnniNbrPeerPortId_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 11, 1, 1),
    _PnniNbrPeerPortId_Type()
)
pnniNbrPeerPortId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pnniNbrPeerPortId.setStatus("current")
if mibBuilder.loadTexts:
    pnniNbrPeerPortId.setDescription("The port ID of a port to the neighboring peer that is in the Hello state 2-Way Inside.")
_PnniNbrPeerPortFloodStatus_Type = TruthValue
_PnniNbrPeerPortFloodStatus_Object = MibTableColumn
pnniNbrPeerPortFloodStatus = _PnniNbrPeerPortFloodStatus_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 11, 1, 2),
    _PnniNbrPeerPortFloodStatus_Type()
)
pnniNbrPeerPortFloodStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniNbrPeerPortFloodStatus.setStatus("current")
if mibBuilder.loadTexts:
    pnniNbrPeerPortFloodStatus.setDescription("Indicates whether the port is being used for transmission of flooding and database synchronization information to the neighboring peer.")
_PnniSvccRccTable_Object = MibTable
pnniSvccRccTable = _PnniSvccRccTable_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 12)
)
if mibBuilder.loadTexts:
    pnniSvccRccTable.setStatus("current")
if mibBuilder.loadTexts:
    pnniSvccRccTable.setReference("ATM Forum PNNI 1.0 Sections 5.5.6, 5.6.3.1")
if mibBuilder.loadTexts:
    pnniSvccRccTable.setDescription("A table containing the attributes necessary to analyze the operation of the PNNI protocol on SVCC-based Routing Control Channels. This entire object is read-only, reflecting the fact that SVCC-based RCCs are established dynamically during operation of the PNNI protocol rather than configured.")
_PnniSvccRccEntry_Object = MibTableRow
pnniSvccRccEntry = _PnniSvccRccEntry_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 12, 1)
)
pnniSvccRccEntry.setIndexNames(
    (0, "PNNI-MIB", "pnniNodeIndex"),
    (0, "PNNI-MIB", "pnniSvccRccIndex"),
)
if mibBuilder.loadTexts:
    pnniSvccRccEntry.setStatus("current")
if mibBuilder.loadTexts:
    pnniSvccRccEntry.setReference("ATM Forum PNNI 1.0 Sections 5.5.6, 5.6.3.1")
if mibBuilder.loadTexts:
    pnniSvccRccEntry.setDescription("An entry in the table, containing information about an SVCC-based RCC from a PNNI logical node in this switching system.")
_PnniSvccRccIndex_Type = PnniSvccRccIndex
_PnniSvccRccIndex_Object = MibTableColumn
pnniSvccRccIndex = _PnniSvccRccIndex_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 12, 1, 1),
    _PnniSvccRccIndex_Type()
)
pnniSvccRccIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pnniSvccRccIndex.setStatus("current")
if mibBuilder.loadTexts:
    pnniSvccRccIndex.setDescription("An index into the node's tables of SVCC-based RCCs.")
_PnniSvccRccVersion_Type = PnniVersion
_PnniSvccRccVersion_Object = MibTableColumn
pnniSvccRccVersion = _PnniSvccRccVersion_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 12, 1, 2),
    _PnniSvccRccVersion_Type()
)
pnniSvccRccVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniSvccRccVersion.setStatus("current")
if mibBuilder.loadTexts:
    pnniSvccRccVersion.setDescription("The version of the PNNI routing protocol used to exchange information with the neighbor node.")
_PnniSvccRccHelloState_Type = PnniHelloState
_PnniSvccRccHelloState_Object = MibTableColumn
pnniSvccRccHelloState = _PnniSvccRccHelloState_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 12, 1, 3),
    _PnniSvccRccHelloState_Type()
)
pnniSvccRccHelloState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniSvccRccHelloState.setStatus("current")
if mibBuilder.loadTexts:
    pnniSvccRccHelloState.setDescription("The state of the Hello protocol exchange over the SVCC-based RCC. Note: the Down state indicates that the SVCC establishment is in progress.")
_PnniSvccRccRemoteNodeId_Type = PnniNodeId
_PnniSvccRccRemoteNodeId_Object = MibTableColumn
pnniSvccRccRemoteNodeId = _PnniSvccRccRemoteNodeId_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 12, 1, 4),
    _PnniSvccRccRemoteNodeId_Type()
)
pnniSvccRccRemoteNodeId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniSvccRccRemoteNodeId.setStatus("current")
if mibBuilder.loadTexts:
    pnniSvccRccRemoteNodeId.setDescription("The remote node at which the SVCC-based RCC terminates.")
_PnniSvccRccRemoteAtmAddress_Type = PnniAtmAddr
_PnniSvccRccRemoteAtmAddress_Object = MibTableColumn
pnniSvccRccRemoteAtmAddress = _PnniSvccRccRemoteAtmAddress_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 12, 1, 5),
    _PnniSvccRccRemoteAtmAddress_Type()
)
pnniSvccRccRemoteAtmAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniSvccRccRemoteAtmAddress.setStatus("current")
if mibBuilder.loadTexts:
    pnniSvccRccRemoteAtmAddress.setDescription("The ATM End System Address to which SVCC establishment is attempted.")
_PnniSvccRccRcvHellos_Type = Counter32
_PnniSvccRccRcvHellos_Object = MibTableColumn
pnniSvccRccRcvHellos = _PnniSvccRccRcvHellos_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 12, 1, 6),
    _PnniSvccRccRcvHellos_Type()
)
pnniSvccRccRcvHellos.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniSvccRccRcvHellos.setStatus("current")
if mibBuilder.loadTexts:
    pnniSvccRccRcvHellos.setDescription("A count of the number of Hello Packets received over this SVCC-based RCC.")
_PnniSvccRccXmtHellos_Type = Counter32
_PnniSvccRccXmtHellos_Object = MibTableColumn
pnniSvccRccXmtHellos = _PnniSvccRccXmtHellos_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 12, 1, 7),
    _PnniSvccRccXmtHellos_Type()
)
pnniSvccRccXmtHellos.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniSvccRccXmtHellos.setStatus("current")
if mibBuilder.loadTexts:
    pnniSvccRccXmtHellos.setDescription("A count of the number of Hello Packets transmitted over this SVCC-based RCC.")
_PnniSvccRccIfIndex_Type = InterfaceIndex
_PnniSvccRccIfIndex_Object = MibTableColumn
pnniSvccRccIfIndex = _PnniSvccRccIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 12, 1, 8),
    _PnniSvccRccIfIndex_Type()
)
pnniSvccRccIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniSvccRccIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    pnniSvccRccIfIndex.setDescription("The interface from which the SVCC-based RCC leaves the switching system. If the SVCC-based RCC has not yet been established, then this attribute takes the value of zero.")


class _PnniSvccRccVpi_Type(Integer32):
    """Custom type pnniSvccRccVpi based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4095),
    )


_PnniSvccRccVpi_Type.__name__ = "Integer32"
_PnniSvccRccVpi_Object = MibTableColumn
pnniSvccRccVpi = _PnniSvccRccVpi_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 12, 1, 9),
    _PnniSvccRccVpi_Type()
)
pnniSvccRccVpi.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniSvccRccVpi.setStatus("current")
if mibBuilder.loadTexts:
    pnniSvccRccVpi.setDescription("The VPI used at the interface from which the SVCC-based RCC leaves the switching system. If the SVCC-based RCC has not yet been established, then this attribute takes the value of zero ")


class _PnniSvccRccVci_Type(Integer32):
    """Custom type pnniSvccRccVci based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_PnniSvccRccVci_Type.__name__ = "Integer32"
_PnniSvccRccVci_Object = MibTableColumn
pnniSvccRccVci = _PnniSvccRccVci_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 12, 1, 10),
    _PnniSvccRccVci_Type()
)
pnniSvccRccVci.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniSvccRccVci.setStatus("current")
if mibBuilder.loadTexts:
    pnniSvccRccVci.setDescription("The VCI used at the interface from which the SVCC-based RCC leaves the switching system. If the SVCC-based RCC has not yet been established, then this attribute takes the value of zero ")
_PnniPtseTable_Object = MibTable
pnniPtseTable = _PnniPtseTable_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 13)
)
if mibBuilder.loadTexts:
    pnniPtseTable.setStatus("current")
if mibBuilder.loadTexts:
    pnniPtseTable.setReference("ATM Forum PNNI 1.0 Section 5.8.2")
if mibBuilder.loadTexts:
    pnniPtseTable.setDescription("The pnniPtse object contains the attributes that describe the most recent instances of PTSEs in a node's topology database. A concatenation of the Node Identifier of the local node that received the PTSE, the originating Node's Node Identifier and the PTSE Identifier are used to form the instance ID for an instance of this object.")
_PnniPtseEntry_Object = MibTableRow
pnniPtseEntry = _PnniPtseEntry_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 13, 1)
)
pnniPtseEntry.setIndexNames(
    (0, "PNNI-MIB", "pnniNodeIndex"),
    (0, "PNNI-MIB", "pnniPtseOriginatingNodeId"),
    (0, "PNNI-MIB", "pnniPtseId"),
)
if mibBuilder.loadTexts:
    pnniPtseEntry.setStatus("current")
if mibBuilder.loadTexts:
    pnniPtseEntry.setReference("ATM Forum PNNI 1.0 Section 5.8.2")
if mibBuilder.loadTexts:
    pnniPtseEntry.setDescription("An entry in the table, containing information about a PTSE in the topology database of a PNNI logical node in this switching system.")
_PnniPtseOriginatingNodeId_Type = PnniNodeId
_PnniPtseOriginatingNodeId_Object = MibTableColumn
pnniPtseOriginatingNodeId = _PnniPtseOriginatingNodeId_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 13, 1, 1),
    _PnniPtseOriginatingNodeId_Type()
)
pnniPtseOriginatingNodeId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pnniPtseOriginatingNodeId.setStatus("current")
if mibBuilder.loadTexts:
    pnniPtseOriginatingNodeId.setDescription("The Node Identifier of the node that originated the PTSE.")
_PnniPtseId_Type = Unsigned32
_PnniPtseId_Object = MibTableColumn
pnniPtseId = _PnniPtseId_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 13, 1, 2),
    _PnniPtseId_Type()
)
pnniPtseId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pnniPtseId.setStatus("current")
if mibBuilder.loadTexts:
    pnniPtseId.setDescription("The value of the PTSE Identifier assigned to the PTSE by its originator.")


class _PnniPtseType_Type(Integer32):
    """Custom type pnniPtseType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              96,
              97,
              224,
              256,
              288,
              289)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("nodalStateParameters", 96),
          ("nodalInformation", 97),
          ("internalReachableAddresses", 224),
          ("exteriorReachableAddresses", 256),
          ("horizontalLinks", 288),
          ("uplinks", 289))
    )


_PnniPtseType_Type.__name__ = "Integer32"
_PnniPtseType_Object = MibTableColumn
pnniPtseType = _PnniPtseType_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 13, 1, 3),
    _PnniPtseType_Type()
)
pnniPtseType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniPtseType.setStatus("current")
if mibBuilder.loadTexts:
    pnniPtseType.setDescription("The type of information contained in the PTSE.")
_PnniPtseSequenceNum_Type = Unsigned32
_PnniPtseSequenceNum_Object = MibTableColumn
pnniPtseSequenceNum = _PnniPtseSequenceNum_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 13, 1, 4),
    _PnniPtseSequenceNum_Type()
)
pnniPtseSequenceNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniPtseSequenceNum.setStatus("current")
if mibBuilder.loadTexts:
    pnniPtseSequenceNum.setDescription("The sequence number of the instance of the PTSE as it appears in the local topology database.")


class _PnniPtseChecksum_Type(Unsigned32):
    """Custom type pnniPtseChecksum based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_PnniPtseChecksum_Type.__name__ = "Unsigned32"
_PnniPtseChecksum_Object = MibTableColumn
pnniPtseChecksum = _PnniPtseChecksum_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 13, 1, 5),
    _PnniPtseChecksum_Type()
)
pnniPtseChecksum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniPtseChecksum.setStatus("current")
if mibBuilder.loadTexts:
    pnniPtseChecksum.setDescription("The value of the PTSE checksum as it appears in the local topology database.")


class _PnniPtseLifeTime_Type(Unsigned32):
    """Custom type pnniPtseLifeTime based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_PnniPtseLifeTime_Type.__name__ = "Unsigned32"
_PnniPtseLifeTime_Object = MibTableColumn
pnniPtseLifeTime = _PnniPtseLifeTime_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 13, 1, 6),
    _PnniPtseLifeTime_Type()
)
pnniPtseLifeTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniPtseLifeTime.setStatus("current")
if mibBuilder.loadTexts:
    pnniPtseLifeTime.setUnits("seconds")
if mibBuilder.loadTexts:
    pnniPtseLifeTime.setDescription("The value of the remaining lifetime for the given PTSE as it appears in the local topology database.")


class _PnniPtseInfo_Type(OctetString):
    """Custom type pnniPtseInfo based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 65535),
    )


_PnniPtseInfo_Type.__name__ = "OctetString"
_PnniPtseInfo_Object = MibTableColumn
pnniPtseInfo = _PnniPtseInfo_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 13, 1, 7),
    _PnniPtseInfo_Type()
)
pnniPtseInfo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniPtseInfo.setStatus("current")
if mibBuilder.loadTexts:
    pnniPtseInfo.setDescription("An unformatted hexadecimal dump of the PTSE contents in full. Note: If the size of the PTSE contents is larger than the maximum size of SNMP packets then this is truncated.")
_PnniMapTable_Object = MibTable
pnniMapTable = _PnniMapTable_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 14)
)
if mibBuilder.loadTexts:
    pnniMapTable.setStatus("current")
if mibBuilder.loadTexts:
    pnniMapTable.setDescription("A table containing attributes necessary to find and analyze the operation of all links and nodes within the PNNI hierarchy, as seen from the perspective of a local node. An instance of a pnniMap Object describes a link in terms of a node at one end of the link. Normally there will be two instances of the pnniMap object in the MIB for each horizontal link. The two instances provide information for Network management to map port identifiers from the nodes at both ends to the link between them. A concatenation of the Local Node Index, Originating Node Identifier and Originating Port Identifier are used to form the instance ID for this object. This entire object is read-only, reflecting the fact that the map is discovered dynamically during operation of the PNNI protocol rather than configured.")
_PnniMapEntry_Object = MibTableRow
pnniMapEntry = _PnniMapEntry_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 14, 1)
)
pnniMapEntry.setIndexNames(
    (0, "PNNI-MIB", "pnniNodeIndex"),
    (0, "PNNI-MIB", "pnniMapOriginatingNodeId"),
    (0, "PNNI-MIB", "pnniMapOriginatingPortId"),
    (0, "PNNI-MIB", "pnniMapIndex"),
)
if mibBuilder.loadTexts:
    pnniMapEntry.setStatus("current")
if mibBuilder.loadTexts:
    pnniMapEntry.setDescription("An entry in the table, containing connectivity information about a node or link in the PNNI routing domain, as seen from the perspective of a PNNI logical node in this switching system.")
_PnniMapOriginatingNodeId_Type = PnniNodeId
_PnniMapOriginatingNodeId_Object = MibTableColumn
pnniMapOriginatingNodeId = _PnniMapOriginatingNodeId_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 14, 1, 1),
    _PnniMapOriginatingNodeId_Type()
)
pnniMapOriginatingNodeId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pnniMapOriginatingNodeId.setStatus("current")
if mibBuilder.loadTexts:
    pnniMapOriginatingNodeId.setDescription("The node identifier of the node whose connectivity within itself or to other nodes is being described.")
_PnniMapOriginatingPortId_Type = PnniPortId
_PnniMapOriginatingPortId_Object = MibTableColumn
pnniMapOriginatingPortId = _PnniMapOriginatingPortId_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 14, 1, 2),
    _PnniMapOriginatingPortId_Type()
)
pnniMapOriginatingPortId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pnniMapOriginatingPortId.setStatus("current")
if mibBuilder.loadTexts:
    pnniMapOriginatingPortId.setDescription("The port identifier of the port as assigned by the originating node, to which the port is attached.")


class _PnniMapIndex_Type(Integer32):
    """Custom type pnniMapIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_PnniMapIndex_Type.__name__ = "Integer32"
_PnniMapIndex_Object = MibTableColumn
pnniMapIndex = _PnniMapIndex_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 14, 1, 3),
    _PnniMapIndex_Type()
)
pnniMapIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pnniMapIndex.setStatus("current")
if mibBuilder.loadTexts:
    pnniMapIndex.setDescription("An index into the set of link and nodal connectivity associated with the originating node and port. This index is needed since there may be multiple entries for nodal connectivity from a specific node and port pair, in addition to any entry for a horizontal link or uplink.")


class _PnniMapType_Type(Integer32):
    """Custom type pnniMapType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("horizontalLink", 1),
          ("uplink", 2),
          ("node", 3))
    )


_PnniMapType_Type.__name__ = "Integer32"
_PnniMapType_Object = MibTableColumn
pnniMapType = _PnniMapType_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 14, 1, 4),
    _PnniMapType_Type()
)
pnniMapType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniMapType.setStatus("current")
if mibBuilder.loadTexts:
    pnniMapType.setDescription("The type of PNNI entity being described by this entry in the table.")
_PnniMapPeerGroupId_Type = PnniPeerGroupId
_PnniMapPeerGroupId_Object = MibTableColumn
pnniMapPeerGroupId = _PnniMapPeerGroupId_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 14, 1, 5),
    _PnniMapPeerGroupId_Type()
)
pnniMapPeerGroupId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniMapPeerGroupId.setStatus("current")
if mibBuilder.loadTexts:
    pnniMapPeerGroupId.setDescription("Identifies the peer group of the originating node.")
_PnniMapAggrToken_Type = PnniAggrToken
_PnniMapAggrToken_Object = MibTableColumn
pnniMapAggrToken = _PnniMapAggrToken_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 14, 1, 6),
    _PnniMapAggrToken_Type()
)
pnniMapAggrToken.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniMapAggrToken.setStatus("current")
if mibBuilder.loadTexts:
    pnniMapAggrToken.setDescription("For horizontal links to/from LGNs and for uplinks, this attribute contains the derived aggregation token value for this link. For nodes and for horizontal links between lowest-level nodes, this attribute is set to zero.")
_PnniMapRemoteNodeId_Type = PnniNodeId
_PnniMapRemoteNodeId_Object = MibTableColumn
pnniMapRemoteNodeId = _PnniMapRemoteNodeId_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 14, 1, 7),
    _PnniMapRemoteNodeId_Type()
)
pnniMapRemoteNodeId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniMapRemoteNodeId.setStatus("current")
if mibBuilder.loadTexts:
    pnniMapRemoteNodeId.setDescription("For horizontal links and uplinks, this attribute contains the node identifier of the node at the other end of the link from the originating node. If unknown, the PNNI protocol entity sets this attribute's value to (all) zero(s). For nodes, this attribute's value is set to (all) zero(s).")
_PnniMapRemotePortId_Type = PnniPortId
_PnniMapRemotePortId_Object = MibTableColumn
pnniMapRemotePortId = _PnniMapRemotePortId_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 14, 1, 8),
    _PnniMapRemotePortId_Type()
)
pnniMapRemotePortId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniMapRemotePortId.setStatus("current")
if mibBuilder.loadTexts:
    pnniMapRemotePortId.setDescription("For horizontal links and uplinks, this attribute contains the port identifier of the port at the remote end of the link as assigned by the remote node. If unknown, the PNNI protocol entity sets this attribute's value to zero. For nodes, this attribute contains the port identifier of the port at the other end of the spoke or bypass from the originating port. When the originating port ID is zero, a value of zero indicates the default radius. When the originating port ID is non-zero, a value of zero indicates the nodal nucleus.")
_PnniMapVPCapability_Type = TruthValue
_PnniMapVPCapability_Object = MibTableColumn
pnniMapVPCapability = _PnniMapVPCapability_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 14, 1, 9),
    _PnniMapVPCapability_Type()
)
pnniMapVPCapability.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniMapVPCapability.setStatus("current")
if mibBuilder.loadTexts:
    pnniMapVPCapability.setDescription("Indicates whether VPCs can be established across the PNNI entity being described by this entry in the pnniMapTable.")
_PnniMapPtseId_Type = Unsigned32
_PnniMapPtseId_Object = MibTableColumn
pnniMapPtseId = _PnniMapPtseId_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 14, 1, 10),
    _PnniMapPtseId_Type()
)
pnniMapPtseId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniMapPtseId.setStatus("current")
if mibBuilder.loadTexts:
    pnniMapPtseId.setDescription("The value of the PTSE Identifier for the PTSE being originated by the originating node which contains the information group(s) describing the PNNI entity.")
_PnniMapMetricsTag_Type = PnniMetricsTag
_PnniMapMetricsTag_Object = MibTableColumn
pnniMapMetricsTag = _PnniMapMetricsTag_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 14, 1, 11),
    _PnniMapMetricsTag_Type()
)
pnniMapMetricsTag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniMapMetricsTag.setStatus("current")
if mibBuilder.loadTexts:
    pnniMapMetricsTag.setDescription("An arbitrary integer that is used to associate a set of traffic parameters that are always advertised together. Within this set, the parameters are distinguished by the service categories and direction to which a set of parameters apply. This value is used as an index into the pnniMetricsTable. The distinguished value zero indicates that no metrics are associated with the link or nodal connectivity.")
_PnniMapNodeTable_Object = MibTable
pnniMapNodeTable = _PnniMapNodeTable_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 15)
)
if mibBuilder.loadTexts:
    pnniMapNodeTable.setStatus("current")
if mibBuilder.loadTexts:
    pnniMapNodeTable.setDescription("A list of nodes as seen from the perspective of a local node. The pnniMapNodeTable contains all information learned by the local node from nodal information PTSEs. This entire object is read-only, reflecting the fact that the map is discovered dynamically during operation of the PNNI protocol rather than configured.")
_PnniMapNodeEntry_Object = MibTableRow
pnniMapNodeEntry = _PnniMapNodeEntry_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 15, 1)
)
pnniMapNodeEntry.setIndexNames(
    (0, "PNNI-MIB", "pnniNodeIndex"),
    (0, "PNNI-MIB", "pnniMapNodeId"),
)
if mibBuilder.loadTexts:
    pnniMapNodeEntry.setStatus("current")
if mibBuilder.loadTexts:
    pnniMapNodeEntry.setDescription("An entry in the table, containing information about a node in the PNNI routing domain, as seen from the perspective of a logical node in this switching system.")
_PnniMapNodeId_Type = PnniNodeId
_PnniMapNodeId_Object = MibTableColumn
pnniMapNodeId = _PnniMapNodeId_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 15, 1, 1),
    _PnniMapNodeId_Type()
)
pnniMapNodeId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pnniMapNodeId.setStatus("current")
if mibBuilder.loadTexts:
    pnniMapNodeId.setDescription("Identifies the node whose nodal information is being described.")
_PnniMapNodePeerGroupId_Type = PnniPeerGroupId
_PnniMapNodePeerGroupId_Object = MibTableColumn
pnniMapNodePeerGroupId = _PnniMapNodePeerGroupId_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 15, 1, 2),
    _PnniMapNodePeerGroupId_Type()
)
pnniMapNodePeerGroupId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniMapNodePeerGroupId.setStatus("current")
if mibBuilder.loadTexts:
    pnniMapNodePeerGroupId.setDescription("Identifies the peer group of the originating node.")
_PnniMapNodeAtmAddress_Type = PnniAtmAddr
_PnniMapNodeAtmAddress_Object = MibTableColumn
pnniMapNodeAtmAddress = _PnniMapNodeAtmAddress_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 15, 1, 3),
    _PnniMapNodeAtmAddress_Type()
)
pnniMapNodeAtmAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniMapNodeAtmAddress.setStatus("current")
if mibBuilder.loadTexts:
    pnniMapNodeAtmAddress.setDescription("The ATM End System Address of the originating node.")
_PnniMapNodeRestrictedTransit_Type = TruthValue
_PnniMapNodeRestrictedTransit_Object = MibTableColumn
pnniMapNodeRestrictedTransit = _PnniMapNodeRestrictedTransit_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 15, 1, 4),
    _PnniMapNodeRestrictedTransit_Type()
)
pnniMapNodeRestrictedTransit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniMapNodeRestrictedTransit.setStatus("current")
if mibBuilder.loadTexts:
    pnniMapNodeRestrictedTransit.setDescription("Indicates whether the originating node is restricted to only allow support of SVCs originating or terminating at this node. A value of `true' indicates that the transit capabilities are restricted, i.e., transit connections are not allowed, whereas a value of `false' indicates that transit connections are allowed. This attribute reflects the setting of the restricted transit bit received in the nodal information PTSE of the originating node.")
_PnniMapNodeComplexRep_Type = TruthValue
_PnniMapNodeComplexRep_Object = MibTableColumn
pnniMapNodeComplexRep = _PnniMapNodeComplexRep_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 15, 1, 5),
    _PnniMapNodeComplexRep_Type()
)
pnniMapNodeComplexRep.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniMapNodeComplexRep.setStatus("current")
if mibBuilder.loadTexts:
    pnniMapNodeComplexRep.setDescription("Indicates whether the originating node uses the complex node representation. If the value is `true', the spokes and bypasses that make up the complex node representation should be found in the pnniMapTable. This attribute reflects the setting of the nodal representation bit received in the nodal information PTSE of the originating node.")
_PnniMapNodeRestrictedBranching_Type = TruthValue
_PnniMapNodeRestrictedBranching_Object = MibTableColumn
pnniMapNodeRestrictedBranching = _PnniMapNodeRestrictedBranching_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 15, 1, 6),
    _PnniMapNodeRestrictedBranching_Type()
)
pnniMapNodeRestrictedBranching.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniMapNodeRestrictedBranching.setStatus("current")
if mibBuilder.loadTexts:
    pnniMapNodeRestrictedBranching.setDescription("Indicates whether the originating node is able to support additional branches. If the value is 'false', then it can support additional branches. This attribute reflects the setting of the restricted branching bit received in the nodal information PTSE of the originating node.")
_PnniMapNodeDatabaseOverload_Type = TruthValue
_PnniMapNodeDatabaseOverload_Object = MibTableColumn
pnniMapNodeDatabaseOverload = _PnniMapNodeDatabaseOverload_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 15, 1, 7),
    _PnniMapNodeDatabaseOverload_Type()
)
pnniMapNodeDatabaseOverload.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniMapNodeDatabaseOverload.setStatus("current")
if mibBuilder.loadTexts:
    pnniMapNodeDatabaseOverload.setDescription("Indicates whether the originating node is currently operating in topology database overload state. This attribute has the same value as the Non-transit for PGL Election bit in the nodal information group originated by this node.")
_PnniMapNodeIAmLeader_Type = TruthValue
_PnniMapNodeIAmLeader_Object = MibTableColumn
pnniMapNodeIAmLeader = _PnniMapNodeIAmLeader_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 15, 1, 8),
    _PnniMapNodeIAmLeader_Type()
)
pnniMapNodeIAmLeader.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniMapNodeIAmLeader.setStatus("current")
if mibBuilder.loadTexts:
    pnniMapNodeIAmLeader.setDescription("Indicates whether the originating node claims to be peer group leader of its peer group. This attribute reflects the setting of the 'I am Leader' bit received in the nodal information PTSE of the originating node.")


class _PnniMapNodeLeadershipPriority_Type(Integer32):
    """Custom type pnniMapNodeLeadershipPriority based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_PnniMapNodeLeadershipPriority_Type.__name__ = "Integer32"
_PnniMapNodeLeadershipPriority_Object = MibTableColumn
pnniMapNodeLeadershipPriority = _PnniMapNodeLeadershipPriority_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 15, 1, 9),
    _PnniMapNodeLeadershipPriority_Type()
)
pnniMapNodeLeadershipPriority.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniMapNodeLeadershipPriority.setStatus("current")
if mibBuilder.loadTexts:
    pnniMapNodeLeadershipPriority.setDescription("The Leadership priority value advertised by the originating node.")
_PnniMapNodePreferredPgl_Type = PnniNodeId
_PnniMapNodePreferredPgl_Object = MibTableColumn
pnniMapNodePreferredPgl = _PnniMapNodePreferredPgl_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 15, 1, 10),
    _PnniMapNodePreferredPgl_Type()
)
pnniMapNodePreferredPgl.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniMapNodePreferredPgl.setStatus("current")
if mibBuilder.loadTexts:
    pnniMapNodePreferredPgl.setDescription("Identifies the node which the originating node believes should be or is peer group leader of its peer group. If the originating node has not chosen a Preferred PGL, this attribute's value is set to (all) zero(s).")
_PnniMapNodeParentNodeId_Type = PnniNodeId
_PnniMapNodeParentNodeId_Object = MibTableColumn
pnniMapNodeParentNodeId = _PnniMapNodeParentNodeId_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 15, 1, 11),
    _PnniMapNodeParentNodeId_Type()
)
pnniMapNodeParentNodeId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniMapNodeParentNodeId.setStatus("current")
if mibBuilder.loadTexts:
    pnniMapNodeParentNodeId.setDescription("When the originating node is a peer group leader, indicates the node ID of the parent LGN. If the originating node is not peer group leader of its peer group, this attribute's value is set to (all) zero(s).")
_PnniMapNodeParentAtmAddress_Type = PnniAtmAddr
_PnniMapNodeParentAtmAddress_Object = MibTableColumn
pnniMapNodeParentAtmAddress = _PnniMapNodeParentAtmAddress_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 15, 1, 12),
    _PnniMapNodeParentAtmAddress_Type()
)
pnniMapNodeParentAtmAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniMapNodeParentAtmAddress.setStatus("current")
if mibBuilder.loadTexts:
    pnniMapNodeParentAtmAddress.setDescription("When the originating node is a peer group leader, indicates the ATM address of the parent LGN. If the originating node is not peer group leader of its peer group, this attribute's value is set to (all) zero(s).")
_PnniMapNodeParentPeerGroupId_Type = PnniPeerGroupId
_PnniMapNodeParentPeerGroupId_Object = MibTableColumn
pnniMapNodeParentPeerGroupId = _PnniMapNodeParentPeerGroupId_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 15, 1, 13),
    _PnniMapNodeParentPeerGroupId_Type()
)
pnniMapNodeParentPeerGroupId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniMapNodeParentPeerGroupId.setStatus("current")
if mibBuilder.loadTexts:
    pnniMapNodeParentPeerGroupId.setDescription("When the originating node is a peer group leader, indicates the node's parent peer group ID. If the originating node is not peer group leader of its peer group, this attribute's value is set to (all) zero(s).")
_PnniMapNodeParentPglNodeId_Type = PnniNodeId
_PnniMapNodeParentPglNodeId_Object = MibTableColumn
pnniMapNodeParentPglNodeId = _PnniMapNodeParentPglNodeId_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 15, 1, 14),
    _PnniMapNodeParentPglNodeId_Type()
)
pnniMapNodeParentPglNodeId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniMapNodeParentPglNodeId.setStatus("current")
if mibBuilder.loadTexts:
    pnniMapNodeParentPglNodeId.setDescription("When the originating node is a peer group leader, identifies the node elected as peer group leader of the parent peer group. If the originating node is not peer group leader of its peer group, this attribute's value is set to (all) zero(s).")
_PnniMapAddrTable_Object = MibTable
pnniMapAddrTable = _PnniMapAddrTable_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 16)
)
if mibBuilder.loadTexts:
    pnniMapAddrTable.setStatus("current")
if mibBuilder.loadTexts:
    pnniMapAddrTable.setDescription("The pnniMapAddr MIB Object contains a list of all reachable addresses from each node visible to the local node. The Local Node Index, Advertising Node ID, Advertised Port ID, Reachable Address, and Address prefix length are combined to form an instance ID for this object. The entire object is read-only, reflecting the fact that reachable addresses are discovered during dynamic operation of the PNNI protocol rather than configured.")
_PnniMapAddrEntry_Object = MibTableRow
pnniMapAddrEntry = _PnniMapAddrEntry_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 16, 1)
)
pnniMapAddrEntry.setIndexNames(
    (0, "PNNI-MIB", "pnniNodeIndex"),
    (0, "PNNI-MIB", "pnniMapAddrAdvertisingNodeId"),
    (0, "PNNI-MIB", "pnniMapAddrAdvertisedPortId"),
    (0, "PNNI-MIB", "pnniMapAddrIndex"),
)
if mibBuilder.loadTexts:
    pnniMapAddrEntry.setStatus("current")
if mibBuilder.loadTexts:
    pnniMapAddrEntry.setDescription("An entry in the table, containing information about an address prefix reachable from a node in the PNNI routing domain, as seen from the perspective of a PNNI logical node in this switching system.")
_PnniMapAddrAdvertisingNodeId_Type = PnniNodeId
_PnniMapAddrAdvertisingNodeId_Object = MibTableColumn
pnniMapAddrAdvertisingNodeId = _PnniMapAddrAdvertisingNodeId_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 16, 1, 1),
    _PnniMapAddrAdvertisingNodeId_Type()
)
pnniMapAddrAdvertisingNodeId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pnniMapAddrAdvertisingNodeId.setStatus("current")
if mibBuilder.loadTexts:
    pnniMapAddrAdvertisingNodeId.setDescription("The node ID of a node advertising reachability to the address prefix.")
_PnniMapAddrAdvertisedPortId_Type = PnniPortId
_PnniMapAddrAdvertisedPortId_Object = MibTableColumn
pnniMapAddrAdvertisedPortId = _PnniMapAddrAdvertisedPortId_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 16, 1, 2),
    _PnniMapAddrAdvertisedPortId_Type()
)
pnniMapAddrAdvertisedPortId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pnniMapAddrAdvertisedPortId.setStatus("current")
if mibBuilder.loadTexts:
    pnniMapAddrAdvertisedPortId.setDescription("The port identifier used from the advertising node to reach the given address prefix.")


class _PnniMapAddrIndex_Type(Integer32):
    """Custom type pnniMapAddrIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_PnniMapAddrIndex_Type.__name__ = "Integer32"
_PnniMapAddrIndex_Object = MibTableColumn
pnniMapAddrIndex = _PnniMapAddrIndex_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 16, 1, 3),
    _PnniMapAddrIndex_Type()
)
pnniMapAddrIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pnniMapAddrIndex.setStatus("current")
if mibBuilder.loadTexts:
    pnniMapAddrIndex.setDescription("An arbitrary index that is used to enumerate all of the addresses advertised by the specified node.")
_PnniMapAddrAddress_Type = AtmAddrPrefix
_PnniMapAddrAddress_Object = MibTableColumn
pnniMapAddrAddress = _PnniMapAddrAddress_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 16, 1, 4),
    _PnniMapAddrAddress_Type()
)
pnniMapAddrAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniMapAddrAddress.setStatus("current")
if mibBuilder.loadTexts:
    pnniMapAddrAddress.setDescription("The value of the ATM End System Address prefix.")
_PnniMapAddrPrefixLength_Type = PnniPrefixLength
_PnniMapAddrPrefixLength_Object = MibTableColumn
pnniMapAddrPrefixLength = _PnniMapAddrPrefixLength_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 16, 1, 5),
    _PnniMapAddrPrefixLength_Type()
)
pnniMapAddrPrefixLength.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniMapAddrPrefixLength.setStatus("current")
if mibBuilder.loadTexts:
    pnniMapAddrPrefixLength.setDescription("The Prefix length to be applied to the ATM End System Address prefix.")
_PnniMapTnsTable_Object = MibTable
pnniMapTnsTable = _PnniMapTnsTable_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 17)
)
if mibBuilder.loadTexts:
    pnniMapTnsTable.setStatus("current")
if mibBuilder.loadTexts:
    pnniMapTnsTable.setDescription("A list of all reachable transit networks from each node visible to the local node. The Local Node Index, Advertising Node ID, Advertised Port ID, Transit Network Type, Transit Network Plan, and Transit Network ID are combined to form an instance ID for this object. The entire object is read-only, reflecting the fact that reachable transit networks are discovered during dynamic operation of the PNNI protocol rather than configured.")
_PnniMapTnsEntry_Object = MibTableRow
pnniMapTnsEntry = _PnniMapTnsEntry_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 17, 1)
)
pnniMapTnsEntry.setIndexNames(
    (0, "PNNI-MIB", "pnniNodeIndex"),
    (0, "PNNI-MIB", "pnniMapTnsAdvertisingNodeId"),
    (0, "PNNI-MIB", "pnniMapTnsAdvertisedPortId"),
    (0, "PNNI-MIB", "pnniMapTnsType"),
    (0, "PNNI-MIB", "pnniMapTnsPlan"),
    (0, "PNNI-MIB", "pnniMapTnsId"),
)
if mibBuilder.loadTexts:
    pnniMapTnsEntry.setStatus("current")
if mibBuilder.loadTexts:
    pnniMapTnsEntry.setDescription("An entry in the table, containing information about a transit network reachable from a node in the PNNI routing domain, as seen from the perspective of a PNNI logical node in this switching system.")
_PnniMapTnsAdvertisingNodeId_Type = PnniNodeId
_PnniMapTnsAdvertisingNodeId_Object = MibTableColumn
pnniMapTnsAdvertisingNodeId = _PnniMapTnsAdvertisingNodeId_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 17, 1, 1),
    _PnniMapTnsAdvertisingNodeId_Type()
)
pnniMapTnsAdvertisingNodeId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pnniMapTnsAdvertisingNodeId.setStatus("current")
if mibBuilder.loadTexts:
    pnniMapTnsAdvertisingNodeId.setDescription("The node ID of a node advertising reachability to the transit network.")
_PnniMapTnsAdvertisedPortId_Type = PnniPortId
_PnniMapTnsAdvertisedPortId_Object = MibTableColumn
pnniMapTnsAdvertisedPortId = _PnniMapTnsAdvertisedPortId_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 17, 1, 2),
    _PnniMapTnsAdvertisedPortId_Type()
)
pnniMapTnsAdvertisedPortId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pnniMapTnsAdvertisedPortId.setStatus("current")
if mibBuilder.loadTexts:
    pnniMapTnsAdvertisedPortId.setDescription("The port identifier used from the advertising node to reach the given transit network.")
_PnniMapTnsType_Type = TnsType
_PnniMapTnsType_Object = MibTableColumn
pnniMapTnsType = _PnniMapTnsType_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 17, 1, 3),
    _PnniMapTnsType_Type()
)
pnniMapTnsType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pnniMapTnsType.setStatus("current")
if mibBuilder.loadTexts:
    pnniMapTnsType.setDescription("The type of network identification used for this transit network.")
_PnniMapTnsPlan_Type = TnsPlan
_PnniMapTnsPlan_Object = MibTableColumn
pnniMapTnsPlan = _PnniMapTnsPlan_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 17, 1, 4),
    _PnniMapTnsPlan_Type()
)
pnniMapTnsPlan.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pnniMapTnsPlan.setStatus("current")
if mibBuilder.loadTexts:
    pnniMapTnsPlan.setDescription("The network identification plan according to which network identification has been assigned.")
_PnniMapTnsId_Type = DisplayString
_PnniMapTnsId_Object = MibTableColumn
pnniMapTnsId = _PnniMapTnsId_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 17, 1, 5),
    _PnniMapTnsId_Type()
)
pnniMapTnsId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniMapTnsId.setStatus("current")
if mibBuilder.loadTexts:
    pnniMapTnsId.setDescription("The value of the transit network identifier.")
_PnniMetricsTable_Object = MibTable
pnniMetricsTable = _PnniMetricsTable_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 18)
)
if mibBuilder.loadTexts:
    pnniMetricsTable.setStatus("current")
if mibBuilder.loadTexts:
    pnniMetricsTable.setReference("ATM Forum PNNI 1.0 Section 5.8.1.1.3")
if mibBuilder.loadTexts:
    pnniMetricsTable.setDescription("This entity's table of PNNI parameters either associated with a PNNI entity or for the connectivity between a PNNI node and a reachable address or transit network.")
_PnniMetricsEntry_Object = MibTableRow
pnniMetricsEntry = _PnniMetricsEntry_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 18, 1)
)
pnniMetricsEntry.setIndexNames(
    (0, "PNNI-MIB", "pnniNodeIndex"),
    (0, "PNNI-MIB", "pnniMetricsTag"),
    (0, "PNNI-MIB", "pnniMetricsDirection"),
    (0, "PNNI-MIB", "pnniMetricsIndex"),
)
if mibBuilder.loadTexts:
    pnniMetricsEntry.setStatus("current")
if mibBuilder.loadTexts:
    pnniMetricsEntry.setReference("ATM Forum PNNI 1.0 Section 5.8.1.1.3")
if mibBuilder.loadTexts:
    pnniMetricsEntry.setDescription("A set of parameters that applies to the connectivity from a certain node and port to another node or port or to one or more reachable address prefixes and/or transit networks, for one (or more) particular service category(s). Note that there can be multiple sets of parameters with the same tag, in which case all sets apply to the specified connectivity.")


class _PnniMetricsTag_Type(PnniMetricsTag):
    """Custom type pnniMetricsTag based on PnniMetricsTag"""
    subtypeSpec = PnniMetricsTag.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_PnniMetricsTag_Type.__name__ = "PnniMetricsTag"
_PnniMetricsTag_Object = MibTableColumn
pnniMetricsTag = _PnniMetricsTag_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 18, 1, 1),
    _PnniMetricsTag_Type()
)
pnniMetricsTag.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pnniMetricsTag.setStatus("current")
if mibBuilder.loadTexts:
    pnniMetricsTag.setDescription("An arbitrary integer that is used to associate a set of traffic parameters that are always advertised together. Within this set, the parameters are distinguished by the service categories and direction to which a set of parameters apply.")


class _PnniMetricsDirection_Type(Integer32):
    """Custom type pnniMetricsDirection based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("incoming", 1),
          ("outgoing", 2))
    )


_PnniMetricsDirection_Type.__name__ = "Integer32"
_PnniMetricsDirection_Object = MibTableColumn
pnniMetricsDirection = _PnniMetricsDirection_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 18, 1, 2),
    _PnniMetricsDirection_Type()
)
pnniMetricsDirection.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pnniMetricsDirection.setStatus("current")
if mibBuilder.loadTexts:
    pnniMetricsDirection.setDescription("The direction, with respect to the advertising node, in which the parameters in this entry apply.")


class _PnniMetricsIndex_Type(Integer32):
    """Custom type pnniMetricsIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_PnniMetricsIndex_Type.__name__ = "Integer32"
_PnniMetricsIndex_Object = MibTableColumn
pnniMetricsIndex = _PnniMetricsIndex_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 18, 1, 3),
    _PnniMetricsIndex_Type()
)
pnniMetricsIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pnniMetricsIndex.setStatus("current")
if mibBuilder.loadTexts:
    pnniMetricsIndex.setDescription("An index into the set of parameters associated with the given tag and direction.")


class _PnniMetricsClasses_Type(Integer32):
    """Custom type pnniMetricsClasses based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 31),
    )


_PnniMetricsClasses_Type.__name__ = "Integer32"
_PnniMetricsClasses_Object = MibTableColumn
pnniMetricsClasses = _PnniMetricsClasses_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 18, 1, 4),
    _PnniMetricsClasses_Type()
)
pnniMetricsClasses.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniMetricsClasses.setStatus("current")
if mibBuilder.loadTexts:
    pnniMetricsClasses.setReference("ATM Forum Traffic Management 4.0 Section 2, ATM Forum PNNI 1.0 Section 5.8.1.1.3.1")
if mibBuilder.loadTexts:
    pnniMetricsClasses.setDescription("The service categories to which this set of parameters applies. This is an integer used as a bit mask with each bit that is set representing a single service category for which the resources indicated are available. Bit 5 represents CBR, bit 4 represents real-time VBR, bit 3 represents non-real-time VBR, bit 2 represents ABR, and bit 1 (LSB) represents UBR.")
_PnniMetricsGcacClp_Type = ClpType
_PnniMetricsGcacClp_Object = MibTableColumn
pnniMetricsGcacClp = _PnniMetricsGcacClp_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 18, 1, 5),
    _PnniMetricsGcacClp_Type()
)
pnniMetricsGcacClp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniMetricsGcacClp.setStatus("current")
if mibBuilder.loadTexts:
    pnniMetricsGcacClp.setReference("ATM Forum PNNI 1.0 Sections 5.8.1.1.3.1, 5.13.4.1")
if mibBuilder.loadTexts:
    pnniMetricsGcacClp.setDescription("Indicates whether the advertised GCAC parameters apply for CLP=0 traffic or for CLP=0+1 traffic.")


class _PnniMetricsAdminWeight_Type(Unsigned32):
    """Custom type pnniMetricsAdminWeight based on Unsigned32"""
    defaultValue = 5040

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 16777215),
    )


_PnniMetricsAdminWeight_Type.__name__ = "Unsigned32"
_PnniMetricsAdminWeight_Object = MibTableColumn
pnniMetricsAdminWeight = _PnniMetricsAdminWeight_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 18, 1, 6),
    _PnniMetricsAdminWeight_Type()
)
pnniMetricsAdminWeight.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniMetricsAdminWeight.setStatus("current")
if mibBuilder.loadTexts:
    pnniMetricsAdminWeight.setReference("ATM Forum PNNI 1.0 Section 5.8.1.1.3.4")
if mibBuilder.loadTexts:
    pnniMetricsAdminWeight.setDescription("The administrative weight from the advertising node to the remote end of the PNNI entity or to the reachable address or transit network, for the specified service categories.")


class _PnniMetrics1_Type(Unsigned32):
    """Custom type pnniMetrics1 based on Unsigned32"""
    defaultValue = 4294967295


_PnniMetrics1_Type.__name__ = "Unsigned32"
_PnniMetrics1_Object = MibTableColumn
pnniMetrics1 = _PnniMetrics1_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 18, 1, 7),
    _PnniMetrics1_Type()
)
pnniMetrics1.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniMetrics1.setStatus("current")
if mibBuilder.loadTexts:
    pnniMetrics1.setReference("ATM Forum PNNI 1.0 Section 5.8.1.1.3.7")
if mibBuilder.loadTexts:
    pnniMetrics1.setDescription("An alternate routing parameter from the advertising node to the remote end of the PNNI entity or to the reachable address or transit network, for the specified service categories. For information learned from PNNI nodes, this is the maximum cell rate in cells per second for the specified service categories. If this parameter is not used, its value should be set to 0xFFFFFFFF.")


class _PnniMetrics2_Type(Unsigned32):
    """Custom type pnniMetrics2 based on Unsigned32"""
    defaultValue = 4294967295


_PnniMetrics2_Type.__name__ = "Unsigned32"
_PnniMetrics2_Object = MibTableColumn
pnniMetrics2 = _PnniMetrics2_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 18, 1, 8),
    _PnniMetrics2_Type()
)
pnniMetrics2.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniMetrics2.setStatus("current")
if mibBuilder.loadTexts:
    pnniMetrics2.setReference("ATM Forum PNNI 1.0 Section 5.8.1.1.3.8")
if mibBuilder.loadTexts:
    pnniMetrics2.setDescription("An alternate routing parameter from the advertising node to the remote end of the PNNI entity or to the reachable address or transit network, for the specified service categories. For information learned from PNNI nodes, this is the available cell rate in cells per second for the specified service categories. If this parameter is not used, its value should be set to 0xFFFFFFFF.")


class _PnniMetrics3_Type(Unsigned32):
    """Custom type pnniMetrics3 based on Unsigned32"""
    defaultValue = 4294967295


_PnniMetrics3_Type.__name__ = "Unsigned32"
_PnniMetrics3_Object = MibTableColumn
pnniMetrics3 = _PnniMetrics3_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 18, 1, 9),
    _PnniMetrics3_Type()
)
pnniMetrics3.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniMetrics3.setStatus("current")
if mibBuilder.loadTexts:
    pnniMetrics3.setReference("ATM Forum PNNI 1.0 Section 5.8.1.1.3.3")
if mibBuilder.loadTexts:
    pnniMetrics3.setDescription("An alternate routing parameter from the advertising node to the remote end of the PNNI entity or to the reachable address or transit network, for the specified service categories. For information learned from PNNI nodes, this is the maximum cell transfer delay in microseconds for the specified service categories. If this parameter is not used, its value should be set to 0xFFFFFFFF.")


class _PnniMetrics4_Type(Unsigned32):
    """Custom type pnniMetrics4 based on Unsigned32"""
    defaultValue = 4294967295


_PnniMetrics4_Type.__name__ = "Unsigned32"
_PnniMetrics4_Object = MibTableColumn
pnniMetrics4 = _PnniMetrics4_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 18, 1, 10),
    _PnniMetrics4_Type()
)
pnniMetrics4.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniMetrics4.setStatus("current")
if mibBuilder.loadTexts:
    pnniMetrics4.setReference("ATM Forum PNNI 1.0 Section 5.8.1.1.3.2")
if mibBuilder.loadTexts:
    pnniMetrics4.setDescription("An alternate routing parameter from the advertising node to the remote end of the PNNI entity or to the reachable address or transit network, for the specified service categories. For information learned from PNNI nodes, this is the cell delay variation in microseconds for the specified service categories. If this parameter is not used, its value should be set to 0xFFFFFFFF.")


class _PnniMetrics5_Type(Unsigned32):
    """Custom type pnniMetrics5 based on Unsigned32"""
    defaultValue = 4294967295


_PnniMetrics5_Type.__name__ = "Unsigned32"
_PnniMetrics5_Object = MibTableColumn
pnniMetrics5 = _PnniMetrics5_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 18, 1, 11),
    _PnniMetrics5_Type()
)
pnniMetrics5.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniMetrics5.setStatus("current")
if mibBuilder.loadTexts:
    pnniMetrics5.setReference("ATM Forum PNNI 1.0 Section 5.8.1.1.3.5")
if mibBuilder.loadTexts:
    pnniMetrics5.setDescription("An alternate routing parameter from the advertising node to the remote end of the PNNI entity or to the reachable address or transit network, for the specified service categories. For PNNI, this is the cell loss ratio for CLP=0 traffic for the specified service categories. The cell loss ratio value is computed as 10**(-n) where 'n' is the value returned in this variable. If this parameter is not used, its value should be set to 0xFFFFFFFF.")


class _PnniMetrics6_Type(Unsigned32):
    """Custom type pnniMetrics6 based on Unsigned32"""
    defaultValue = 4294967295


_PnniMetrics6_Type.__name__ = "Unsigned32"
_PnniMetrics6_Object = MibTableColumn
pnniMetrics6 = _PnniMetrics6_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 18, 1, 12),
    _PnniMetrics6_Type()
)
pnniMetrics6.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniMetrics6.setStatus("current")
if mibBuilder.loadTexts:
    pnniMetrics6.setReference("ATM Forum PNNI 1.0 Section 5.8.1.1.3.6")
if mibBuilder.loadTexts:
    pnniMetrics6.setDescription("An alternate routing parameter from the advertising node to the remote end of the PNNI entity or to the reachable address or transit network, for the specified service categories. For PNNI, this is the cell loss ratio for CLP=0+1 traffic for the specified service categories. The cell loss ratio value is computed as 10**(-n) where 'n' is the value returned in this variable. If this parameter is not used, its value should be set to 0xFFFFFFFF.")


class _PnniMetrics7_Type(Unsigned32):
    """Custom type pnniMetrics7 based on Unsigned32"""
    defaultValue = 4294967295


_PnniMetrics7_Type.__name__ = "Unsigned32"
_PnniMetrics7_Object = MibTableColumn
pnniMetrics7 = _PnniMetrics7_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 18, 1, 13),
    _PnniMetrics7_Type()
)
pnniMetrics7.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniMetrics7.setStatus("current")
if mibBuilder.loadTexts:
    pnniMetrics7.setReference("ATM Forum PNNI 1.0 Section 5.8.1.1.3.9")
if mibBuilder.loadTexts:
    pnniMetrics7.setDescription("An alternate routing parameter from the advertising node to the remote end of the PNNI entity or to the reachable address or transit network, for the specified service categories. For information learned from PNNI nodes, this is the cell rate margin in cells per second for the specified service categories. If this parameter is not used, its value should be set to 0xFFFFFFFF.")


class _PnniMetrics8_Type(Unsigned32):
    """Custom type pnniMetrics8 based on Unsigned32"""
    defaultValue = 4294967295


_PnniMetrics8_Type.__name__ = "Unsigned32"
_PnniMetrics8_Object = MibTableColumn
pnniMetrics8 = _PnniMetrics8_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 18, 1, 14),
    _PnniMetrics8_Type()
)
pnniMetrics8.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniMetrics8.setStatus("current")
if mibBuilder.loadTexts:
    pnniMetrics8.setReference("ATM Forum PNNI 1.0 Section 5.8.1.1.3.10")
if mibBuilder.loadTexts:
    pnniMetrics8.setDescription("An alternate routing parameter from the advertising node to the remote end of the PNNI entity or to the reachable address or transit network, for the specified service categories. For information learned from PNNI nodes, this is the variance factor in units of 2**(-8) for the specified service categories. If this parameter is not used, its value should be set to 0xFFFFFFFF.")
_PnniMetricsRowStatus_Type = RowStatus
_PnniMetricsRowStatus_Object = MibTableColumn
pnniMetricsRowStatus = _PnniMetricsRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 18, 1, 15),
    _PnniMetricsRowStatus_Type()
)
pnniMetricsRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniMetricsRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    pnniMetricsRowStatus.setDescription("To create, delete, activate and de-activate a set of metrics.")
_PnniRoutingGroup_ObjectIdentity = ObjectIdentity
pnniRoutingGroup = _PnniRoutingGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19)
)
_PnniRouteBaseGroup_ObjectIdentity = ObjectIdentity
pnniRouteBaseGroup = _PnniRouteBaseGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 1)
)
_PnniRouteNodeNumber_Type = Gauge32
_PnniRouteNodeNumber_Object = MibScalar
pnniRouteNodeNumber = _PnniRouteNodeNumber_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 1, 1),
    _PnniRouteNodeNumber_Type()
)
pnniRouteNodeNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniRouteNodeNumber.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteNodeNumber.setDescription("The number of current precalculated PNNI routes to PNNI nodes that are not invalid.")
_PnniRouteAddrNumber_Type = Gauge32
_PnniRouteAddrNumber_Object = MibScalar
pnniRouteAddrNumber = _PnniRouteAddrNumber_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 1, 2),
    _PnniRouteAddrNumber_Type()
)
pnniRouteAddrNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniRouteAddrNumber.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteAddrNumber.setDescription("The number of current PNNI routes from nodes in the PNNI routing domain to addresses and transit networks that are not invalid.")
_PnniRouteNodeTable_Object = MibTable
pnniRouteNodeTable = _PnniRouteNodeTable_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 2)
)
if mibBuilder.loadTexts:
    pnniRouteNodeTable.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteNodeTable.setDescription("This entity's PNNI Routing table (of routes to other nodes).")
_PnniRouteNodeEntry_Object = MibTableRow
pnniRouteNodeEntry = _PnniRouteNodeEntry_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 2, 1)
)
pnniRouteNodeEntry.setIndexNames(
    (0, "PNNI-MIB", "pnniNodeIndex"),
    (0, "PNNI-MIB", "pnniRouteNodeClass"),
    (0, "PNNI-MIB", "pnniRouteNodeDestNodeId"),
    (0, "PNNI-MIB", "pnniRouteNodeDTL"),
)
if mibBuilder.loadTexts:
    pnniRouteNodeEntry.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteNodeEntry.setDescription("A particular route to a particular destination node, under a particular policy.")
_PnniRouteNodeClass_Type = ServiceCategory
_PnniRouteNodeClass_Object = MibTableColumn
pnniRouteNodeClass = _PnniRouteNodeClass_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 2, 1, 1),
    _PnniRouteNodeClass_Type()
)
pnniRouteNodeClass.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pnniRouteNodeClass.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteNodeClass.setDescription("Indicates the service category with which this forwarding table entry is associated.")
_PnniRouteNodeDestNodeId_Type = PnniNodeId
_PnniRouteNodeDestNodeId_Object = MibTableColumn
pnniRouteNodeDestNodeId = _PnniRouteNodeDestNodeId_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 2, 1, 2),
    _PnniRouteNodeDestNodeId_Type()
)
pnniRouteNodeDestNodeId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pnniRouteNodeDestNodeId.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteNodeDestNodeId.setDescription("The node ID of the destination node to which this route proceeds, and at which the DTL stack for this route terminates.")


class _PnniRouteNodeDTL_Type(Integer32):
    """Custom type pnniRouteNodeDTL based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_PnniRouteNodeDTL_Type.__name__ = "Integer32"
_PnniRouteNodeDTL_Object = MibTableColumn
pnniRouteNodeDTL = _PnniRouteNodeDTL_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 2, 1, 3),
    _PnniRouteNodeDTL_Type()
)
pnniRouteNodeDTL.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pnniRouteNodeDTL.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteNodeDTL.setDescription("The index into the owning PNNI node's DTL table of the DTL stack that goes with this route.")


class _PnniRouteNodeDestPortId_Type(PnniPortId):
    """Custom type pnniRouteNodeDestPortId based on PnniPortId"""
    defaultValue = 0


_PnniRouteNodeDestPortId_Type.__name__ = "PnniPortId"
_PnniRouteNodeDestPortId_Object = MibTableColumn
pnniRouteNodeDestPortId = _PnniRouteNodeDestPortId_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 2, 1, 4),
    _PnniRouteNodeDestPortId_Type()
)
pnniRouteNodeDestPortId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniRouteNodeDestPortId.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteNodeDestPortId.setDescription("The port ID of the destination node at which the route terminates. A port ID of zero indicates the node nucleus. When the destination node is represented by the simple node representation, this value should be set to zero.")


class _PnniRouteNodeProto_Type(Integer32):
    """Custom type pnniRouteNodeProto based on Integer32"""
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
          ("local", 2),
          ("mgmt", 3),
          ("pnni", 4))
    )


_PnniRouteNodeProto_Type.__name__ = "Integer32"
_PnniRouteNodeProto_Object = MibTableColumn
pnniRouteNodeProto = _PnniRouteNodeProto_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 2, 1, 5),
    _PnniRouteNodeProto_Type()
)
pnniRouteNodeProto.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniRouteNodeProto.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteNodeProto.setDescription("The routing mechanism via which this route was learned.")
_PnniRouteNodeTimeStamp_Type = TimeStamp
_PnniRouteNodeTimeStamp_Object = MibTableColumn
pnniRouteNodeTimeStamp = _PnniRouteNodeTimeStamp_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 2, 1, 6),
    _PnniRouteNodeTimeStamp_Type()
)
pnniRouteNodeTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniRouteNodeTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteNodeTimeStamp.setDescription("The time at which this route was last updated or otherwise determined to be correct. Note that no semantics of `too old' can be implied except through knowledge of the routing protocol by which the route was learned.")


class _PnniRouteNodeInfo_Type(ObjectIdentifier):
    """Custom type pnniRouteNodeInfo based on ObjectIdentifier"""
    defaultValue = (0, 0)


_PnniRouteNodeInfo_Type.__name__ = "ObjectIdentifier"
_PnniRouteNodeInfo_Object = MibTableColumn
pnniRouteNodeInfo = _PnniRouteNodeInfo_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 2, 1, 7),
    _PnniRouteNodeInfo_Type()
)
pnniRouteNodeInfo.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniRouteNodeInfo.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteNodeInfo.setDescription("A reference to MIB definitions specific to the particular routing protocol which is responsible for this route, as determined by the value specified in the route's pnniRouteNodeProto value. If this information is not present, its value should be set to the OBJECT IDENTIFIER zeroDotZero.")
_PnniRouteNodeGcacClp_Type = ClpType
_PnniRouteNodeGcacClp_Object = MibTableColumn
pnniRouteNodeGcacClp = _PnniRouteNodeGcacClp_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 2, 1, 8),
    _PnniRouteNodeGcacClp_Type()
)
pnniRouteNodeGcacClp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniRouteNodeGcacClp.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteNodeGcacClp.setDescription("For PNNI, indicates whether any advertised GCAC parameters apply for CLP=0 traffic or for CLP=0+1 traffic.")


class _PnniRouteNodeFwdMetricAW_Type(Unsigned32):
    """Custom type pnniRouteNodeFwdMetricAW based on Unsigned32"""
    defaultValue = 4294967295


_PnniRouteNodeFwdMetricAW_Type.__name__ = "Unsigned32"
_PnniRouteNodeFwdMetricAW_Object = MibTableColumn
pnniRouteNodeFwdMetricAW = _PnniRouteNodeFwdMetricAW_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 2, 1, 9),
    _PnniRouteNodeFwdMetricAW_Type()
)
pnniRouteNodeFwdMetricAW.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniRouteNodeFwdMetricAW.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteNodeFwdMetricAW.setReference("ATM Forum PNNI 1.0 Section 5.8.1.1.3.4")
if mibBuilder.loadTexts:
    pnniRouteNodeFwdMetricAW.setDescription("The cumulative administrative weight calculated for the forward direction of this route. If this metric is not used, its value should be set to 0xFFFFFFFF.")


class _PnniRouteNodeFwdMetric1_Type(Unsigned32):
    """Custom type pnniRouteNodeFwdMetric1 based on Unsigned32"""
    defaultValue = 4294967295


_PnniRouteNodeFwdMetric1_Type.__name__ = "Unsigned32"
_PnniRouteNodeFwdMetric1_Object = MibTableColumn
pnniRouteNodeFwdMetric1 = _PnniRouteNodeFwdMetric1_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 2, 1, 10),
    _PnniRouteNodeFwdMetric1_Type()
)
pnniRouteNodeFwdMetric1.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniRouteNodeFwdMetric1.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteNodeFwdMetric1.setReference("ATM Forum PNNI 1.0 Section 5.8.1.1.3.7")
if mibBuilder.loadTexts:
    pnniRouteNodeFwdMetric1.setDescription("An alternate routing parameter for the forward direction of this route. For information learned from PNNI nodes, this is the maximum possible cell rate (in cells per second) for the forward direction of the route. If this parameter is not used, its value should be set to 0xFFFFFFFF.")


class _PnniRouteNodeFwdMetric2_Type(Unsigned32):
    """Custom type pnniRouteNodeFwdMetric2 based on Unsigned32"""
    defaultValue = 4294967295


_PnniRouteNodeFwdMetric2_Type.__name__ = "Unsigned32"
_PnniRouteNodeFwdMetric2_Object = MibTableColumn
pnniRouteNodeFwdMetric2 = _PnniRouteNodeFwdMetric2_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 2, 1, 11),
    _PnniRouteNodeFwdMetric2_Type()
)
pnniRouteNodeFwdMetric2.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniRouteNodeFwdMetric2.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteNodeFwdMetric2.setReference("ATM Forum PNNI 1.0 Section 5.8.1.1.3.8")
if mibBuilder.loadTexts:
    pnniRouteNodeFwdMetric2.setDescription("An alternate routing parameter for the forward direction of this route. For information learned from PNNI nodes, this is the Available cell rate (in cells per second) for the forward direction of the route. Further information on available bandwidth may be obtainable by reference to the nodal advertisements of the nodes in the path. If this parameter is not used, its value should be set to 0xFFFFFFFF.")


class _PnniRouteNodeFwdMetric3_Type(Unsigned32):
    """Custom type pnniRouteNodeFwdMetric3 based on Unsigned32"""
    defaultValue = 4294967295


_PnniRouteNodeFwdMetric3_Type.__name__ = "Unsigned32"
_PnniRouteNodeFwdMetric3_Object = MibTableColumn
pnniRouteNodeFwdMetric3 = _PnniRouteNodeFwdMetric3_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 2, 1, 12),
    _PnniRouteNodeFwdMetric3_Type()
)
pnniRouteNodeFwdMetric3.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniRouteNodeFwdMetric3.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteNodeFwdMetric3.setReference("ATM Forum PNNI 1.0 Section 5.8.1.1.3.3")
if mibBuilder.loadTexts:
    pnniRouteNodeFwdMetric3.setDescription("An alternate routing parameter for the forward direction of this route. For information learned from PNNI nodes, this is the cumulative Maximum Cell Transfer Delay (in microseconds) for the forward direction of the route. If this parameter is not used, its value should be set to 0xFFFFFFFF.")


class _PnniRouteNodeFwdMetric4_Type(Unsigned32):
    """Custom type pnniRouteNodeFwdMetric4 based on Unsigned32"""
    defaultValue = 4294967295


_PnniRouteNodeFwdMetric4_Type.__name__ = "Unsigned32"
_PnniRouteNodeFwdMetric4_Object = MibTableColumn
pnniRouteNodeFwdMetric4 = _PnniRouteNodeFwdMetric4_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 2, 1, 13),
    _PnniRouteNodeFwdMetric4_Type()
)
pnniRouteNodeFwdMetric4.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniRouteNodeFwdMetric4.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteNodeFwdMetric4.setReference("ATM Forum PNNI 1.0 Section 5.8.1.1.3.2")
if mibBuilder.loadTexts:
    pnniRouteNodeFwdMetric4.setDescription("An alternate routing parameter for the forward direction of this route. For information learned from PNNI nodes, this is the cumulative Cell Delay Variation (in microseconds) for the forward direction of the route. If this parameter is not used, its value should be set to 0xFFFFFFFF.")


class _PnniRouteNodeFwdMetric5_Type(Unsigned32):
    """Custom type pnniRouteNodeFwdMetric5 based on Unsigned32"""
    defaultValue = 4294967295


_PnniRouteNodeFwdMetric5_Type.__name__ = "Unsigned32"
_PnniRouteNodeFwdMetric5_Object = MibTableColumn
pnniRouteNodeFwdMetric5 = _PnniRouteNodeFwdMetric5_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 2, 1, 14),
    _PnniRouteNodeFwdMetric5_Type()
)
pnniRouteNodeFwdMetric5.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniRouteNodeFwdMetric5.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteNodeFwdMetric5.setReference("ATM Forum PNNI 1.0 Section 5.8.1.1.3.5")
if mibBuilder.loadTexts:
    pnniRouteNodeFwdMetric5.setDescription("An alternate routing parameter for the forward direction of this route. For information learned from PNNI nodes, this is the cumulative Cell Loss Ratio for CLP=0 traffic for the forward direction of the route. The cell loss ratio value is computed as 10**(-n) where 'n' is the value returned in this variable. If this parameter is not used, its value should be set to 0xFFFFFFFF.")


class _PnniRouteNodeFwdMetric6_Type(Unsigned32):
    """Custom type pnniRouteNodeFwdMetric6 based on Unsigned32"""
    defaultValue = 4294967295


_PnniRouteNodeFwdMetric6_Type.__name__ = "Unsigned32"
_PnniRouteNodeFwdMetric6_Object = MibTableColumn
pnniRouteNodeFwdMetric6 = _PnniRouteNodeFwdMetric6_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 2, 1, 15),
    _PnniRouteNodeFwdMetric6_Type()
)
pnniRouteNodeFwdMetric6.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniRouteNodeFwdMetric6.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteNodeFwdMetric6.setReference("ATM Forum PNNI 1.0 Section 5.8.1.1.3.6")
if mibBuilder.loadTexts:
    pnniRouteNodeFwdMetric6.setDescription("An alternate routing parameter for the forward direction of this route. For information learned from PNNI nodes, this is the cumulative Cell Loss Ratio for CLP=0+1 traffic for the forward direction of the route. The cell loss ratio value is computed as 10**(-n) where 'n' is the value returned in this variable. If this parameter is not used, its value should be set to 0xFFFFFFFF.")


class _PnniRouteNodeFwdMetric7_Type(Unsigned32):
    """Custom type pnniRouteNodeFwdMetric7 based on Unsigned32"""
    defaultValue = 4294967295


_PnniRouteNodeFwdMetric7_Type.__name__ = "Unsigned32"
_PnniRouteNodeFwdMetric7_Object = MibTableColumn
pnniRouteNodeFwdMetric7 = _PnniRouteNodeFwdMetric7_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 2, 1, 16),
    _PnniRouteNodeFwdMetric7_Type()
)
pnniRouteNodeFwdMetric7.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniRouteNodeFwdMetric7.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteNodeFwdMetric7.setReference("ATM Forum PNNI 1.0 Section 5.8.1.1.3.9")
if mibBuilder.loadTexts:
    pnniRouteNodeFwdMetric7.setDescription("An alternate routing parameter for the forward direction of this route. For information learned from PNNI nodes, this is the Cell Rate Margin (in cells per second) for the forward direction of the route. If this parameter is not used, its value should be set to 0xFFFFFFFF.")


class _PnniRouteNodeFwdMetric8_Type(Unsigned32):
    """Custom type pnniRouteNodeFwdMetric8 based on Unsigned32"""
    defaultValue = 4294967295


_PnniRouteNodeFwdMetric8_Type.__name__ = "Unsigned32"
_PnniRouteNodeFwdMetric8_Object = MibTableColumn
pnniRouteNodeFwdMetric8 = _PnniRouteNodeFwdMetric8_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 2, 1, 17),
    _PnniRouteNodeFwdMetric8_Type()
)
pnniRouteNodeFwdMetric8.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniRouteNodeFwdMetric8.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteNodeFwdMetric8.setReference("ATM Forum PNNI 1.0 Section 5.8.1.1.3.10")
if mibBuilder.loadTexts:
    pnniRouteNodeFwdMetric8.setDescription("An alternate routing parameter for the forward direction of this route. For information learned from PNNI nodes, this is the Variance Factor (in units of 2**(-8)) for the forward direction of the route. If this parameter is not used, its value should be set to 0xFFFFFFFF.")


class _PnniRouteNodeBwdMetricAW_Type(Unsigned32):
    """Custom type pnniRouteNodeBwdMetricAW based on Unsigned32"""
    defaultValue = 4294967295


_PnniRouteNodeBwdMetricAW_Type.__name__ = "Unsigned32"
_PnniRouteNodeBwdMetricAW_Object = MibTableColumn
pnniRouteNodeBwdMetricAW = _PnniRouteNodeBwdMetricAW_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 2, 1, 18),
    _PnniRouteNodeBwdMetricAW_Type()
)
pnniRouteNodeBwdMetricAW.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniRouteNodeBwdMetricAW.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteNodeBwdMetricAW.setReference("ATM Forum PNNI 1.0 Section 5.8.1.1.3.4")
if mibBuilder.loadTexts:
    pnniRouteNodeBwdMetricAW.setDescription("The administrative weight calculated for the backward direction of this route. If this metric is not used, its value should be set to 0xFFFFFFFF.")


class _PnniRouteNodeBwdMetric1_Type(Unsigned32):
    """Custom type pnniRouteNodeBwdMetric1 based on Unsigned32"""
    defaultValue = 4294967295


_PnniRouteNodeBwdMetric1_Type.__name__ = "Unsigned32"
_PnniRouteNodeBwdMetric1_Object = MibTableColumn
pnniRouteNodeBwdMetric1 = _PnniRouteNodeBwdMetric1_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 2, 1, 19),
    _PnniRouteNodeBwdMetric1_Type()
)
pnniRouteNodeBwdMetric1.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniRouteNodeBwdMetric1.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteNodeBwdMetric1.setReference("ATM Forum PNNI 1.0 Section 5.8.1.1.3.7")
if mibBuilder.loadTexts:
    pnniRouteNodeBwdMetric1.setDescription("An alternate routing parameter for the backward direction of this route. For information learned from PNNI nodes, this is the maximum possible cell rate (in cells per second) for the backward direction of the route. If this parameter is not used, its value should be set to 0xFFFFFFFF.")


class _PnniRouteNodeBwdMetric2_Type(Unsigned32):
    """Custom type pnniRouteNodeBwdMetric2 based on Unsigned32"""
    defaultValue = 4294967295


_PnniRouteNodeBwdMetric2_Type.__name__ = "Unsigned32"
_PnniRouteNodeBwdMetric2_Object = MibTableColumn
pnniRouteNodeBwdMetric2 = _PnniRouteNodeBwdMetric2_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 2, 1, 20),
    _PnniRouteNodeBwdMetric2_Type()
)
pnniRouteNodeBwdMetric2.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniRouteNodeBwdMetric2.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteNodeBwdMetric2.setReference("ATM Forum PNNI 1.0 Section 5.8.1.1.3.8")
if mibBuilder.loadTexts:
    pnniRouteNodeBwdMetric2.setDescription("An alternate routing parameter for the backward direction of this route. For information learned from PNNI nodes, this is the Available cell rate (in cells per second) for the backward direction of the route. Further information on available bandwidth may be obtainable by reference to the nodal advertisements of the nodes in the path. If this parameter is not used, its value should be set to 0xFFFFFFFF.")


class _PnniRouteNodeBwdMetric3_Type(Unsigned32):
    """Custom type pnniRouteNodeBwdMetric3 based on Unsigned32"""
    defaultValue = 4294967295


_PnniRouteNodeBwdMetric3_Type.__name__ = "Unsigned32"
_PnniRouteNodeBwdMetric3_Object = MibTableColumn
pnniRouteNodeBwdMetric3 = _PnniRouteNodeBwdMetric3_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 2, 1, 21),
    _PnniRouteNodeBwdMetric3_Type()
)
pnniRouteNodeBwdMetric3.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniRouteNodeBwdMetric3.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteNodeBwdMetric3.setReference("ATM Forum PNNI 1.0 Section 5.8.1.1.3.3")
if mibBuilder.loadTexts:
    pnniRouteNodeBwdMetric3.setDescription("An alternate routing parameter for the backward direction of this route. For information learned from PNNI nodes, this is the cumulative Maximum Cell Transfer Delay (in microseconds) for the backward direction of the route. If this parameter is not used, its value should be set to 0xFFFFFFFF.")


class _PnniRouteNodeBwdMetric4_Type(Unsigned32):
    """Custom type pnniRouteNodeBwdMetric4 based on Unsigned32"""
    defaultValue = 4294967295


_PnniRouteNodeBwdMetric4_Type.__name__ = "Unsigned32"
_PnniRouteNodeBwdMetric4_Object = MibTableColumn
pnniRouteNodeBwdMetric4 = _PnniRouteNodeBwdMetric4_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 2, 1, 22),
    _PnniRouteNodeBwdMetric4_Type()
)
pnniRouteNodeBwdMetric4.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniRouteNodeBwdMetric4.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteNodeBwdMetric4.setReference("ATM Forum PNNI 1.0 Section 5.8.1.1.3.2")
if mibBuilder.loadTexts:
    pnniRouteNodeBwdMetric4.setDescription("An alternate routing parameter for the backward direction of this route. For information learned from PNNI nodes, this is the cumulative Cell Delay Variation (in microseconds) for the backward direction of the route. If this parameter is not used, its value should be set to 0xFFFFFFFF.")


class _PnniRouteNodeBwdMetric5_Type(Unsigned32):
    """Custom type pnniRouteNodeBwdMetric5 based on Unsigned32"""
    defaultValue = 4294967295


_PnniRouteNodeBwdMetric5_Type.__name__ = "Unsigned32"
_PnniRouteNodeBwdMetric5_Object = MibTableColumn
pnniRouteNodeBwdMetric5 = _PnniRouteNodeBwdMetric5_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 2, 1, 23),
    _PnniRouteNodeBwdMetric5_Type()
)
pnniRouteNodeBwdMetric5.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniRouteNodeBwdMetric5.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteNodeBwdMetric5.setReference("ATM Forum PNNI 1.0 Section 5.8.1.1.3.5")
if mibBuilder.loadTexts:
    pnniRouteNodeBwdMetric5.setDescription("An alternate routing parameter for the backward direction of this route. For information learned from PNNI nodes, this is the cumulative Cell Loss Ratio for CLP=0 traffic for the backward direction of the route. The cell loss ratio value is computed as 10**(-n) where 'n' is the value returned in this variable. If this parameter is not used, its value should be set to 0xFFFFFFFF.")


class _PnniRouteNodeBwdMetric6_Type(Unsigned32):
    """Custom type pnniRouteNodeBwdMetric6 based on Unsigned32"""
    defaultValue = 4294967295


_PnniRouteNodeBwdMetric6_Type.__name__ = "Unsigned32"
_PnniRouteNodeBwdMetric6_Object = MibTableColumn
pnniRouteNodeBwdMetric6 = _PnniRouteNodeBwdMetric6_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 2, 1, 24),
    _PnniRouteNodeBwdMetric6_Type()
)
pnniRouteNodeBwdMetric6.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniRouteNodeBwdMetric6.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteNodeBwdMetric6.setReference("ATM Forum PNNI 1.0 Section 5.8.1.1.3.6")
if mibBuilder.loadTexts:
    pnniRouteNodeBwdMetric6.setDescription("An alternate routing parameter for the backward direction of this route. For information learned from PNNI nodes, this is the cumulative Cell Loss Ratio for CLP=0+1 traffic for the backward direction of the route. The cell loss ratio value is computed as 10**(-n) where 'n' is the value returned in this variable. If this parameter is not used, its value should be set to 0xFFFFFFFF.")


class _PnniRouteNodeBwdMetric7_Type(Unsigned32):
    """Custom type pnniRouteNodeBwdMetric7 based on Unsigned32"""
    defaultValue = 4294967295


_PnniRouteNodeBwdMetric7_Type.__name__ = "Unsigned32"
_PnniRouteNodeBwdMetric7_Object = MibTableColumn
pnniRouteNodeBwdMetric7 = _PnniRouteNodeBwdMetric7_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 2, 1, 25),
    _PnniRouteNodeBwdMetric7_Type()
)
pnniRouteNodeBwdMetric7.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniRouteNodeBwdMetric7.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteNodeBwdMetric7.setReference("ATM Forum PNNI 1.0 Section 5.8.1.1.3.9")
if mibBuilder.loadTexts:
    pnniRouteNodeBwdMetric7.setDescription("An alternate routing parameter for the backward direction of this route. For information learned from PNNI nodes, this is the Cell Rate Margin (in cells per second) for the backward direction of the route. If this parameter is not used, its value should be set to 0xFFFFFFFF.")


class _PnniRouteNodeBwdMetric8_Type(Unsigned32):
    """Custom type pnniRouteNodeBwdMetric8 based on Unsigned32"""
    defaultValue = 4294967295


_PnniRouteNodeBwdMetric8_Type.__name__ = "Unsigned32"
_PnniRouteNodeBwdMetric8_Object = MibTableColumn
pnniRouteNodeBwdMetric8 = _PnniRouteNodeBwdMetric8_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 2, 1, 26),
    _PnniRouteNodeBwdMetric8_Type()
)
pnniRouteNodeBwdMetric8.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniRouteNodeBwdMetric8.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteNodeBwdMetric8.setReference("ATM Forum PNNI 1.0 Section 5.8.1.1.3.10")
if mibBuilder.loadTexts:
    pnniRouteNodeBwdMetric8.setDescription("An alternate routing parameter for the backward direction of this route. For information learned from PNNI nodes, this is the Variance Factor (in units of 2**(-8)) for the backward direction of the route. If this parameter is not used, its value should be set to 0xFFFFFFFF.")
_PnniRouteNodeVPCapability_Type = TruthValue
_PnniRouteNodeVPCapability_Object = MibTableColumn
pnniRouteNodeVPCapability = _PnniRouteNodeVPCapability_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 2, 1, 27),
    _PnniRouteNodeVPCapability_Type()
)
pnniRouteNodeVPCapability.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniRouteNodeVPCapability.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteNodeVPCapability.setDescription("This attribute indicates whether a VPC setup on this route is possible.")
_PnniRouteNodeStatus_Type = RowStatus
_PnniRouteNodeStatus_Object = MibTableColumn
pnniRouteNodeStatus = _PnniRouteNodeStatus_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 2, 1, 28),
    _PnniRouteNodeStatus_Type()
)
pnniRouteNodeStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniRouteNodeStatus.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteNodeStatus.setDescription("The row status variable, used according to row installation and removal conventions.")
_PnniDTLTable_Object = MibTable
pnniDTLTable = _PnniDTLTable_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 3)
)
if mibBuilder.loadTexts:
    pnniDTLTable.setStatus("current")
if mibBuilder.loadTexts:
    pnniDTLTable.setDescription("The set of all DTL stacks used for the pre-computed routes maintained by this managed entity.")
_PnniDTLEntry_Object = MibTableRow
pnniDTLEntry = _PnniDTLEntry_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 3, 1)
)
pnniDTLEntry.setIndexNames(
    (0, "PNNI-MIB", "pnniNodeIndex"),
    (0, "PNNI-MIB", "pnniDTLIndex"),
    (0, "PNNI-MIB", "pnniDTLEntryIndex"),
)
if mibBuilder.loadTexts:
    pnniDTLEntry.setStatus("current")
if mibBuilder.loadTexts:
    pnniDTLEntry.setDescription("A segment of a DTL stack. The complete DTL stack is formed by traversing the rows of the table for which the pnniDTLIndex is the same. Level transitions are indicated using the pnniDLTLinkType column.")


class _PnniDTLIndex_Type(Integer32):
    """Custom type pnniDTLIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_PnniDTLIndex_Type.__name__ = "Integer32"
_PnniDTLIndex_Object = MibTableColumn
pnniDTLIndex = _PnniDTLIndex_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 3, 1, 1),
    _PnniDTLIndex_Type()
)
pnniDTLIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pnniDTLIndex.setStatus("current")
if mibBuilder.loadTexts:
    pnniDTLIndex.setDescription("The index in the node's DTL table of this DTL stack.")


class _PnniDTLEntryIndex_Type(Integer32):
    """Custom type pnniDTLEntryIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 200),
    )


_PnniDTLEntryIndex_Type.__name__ = "Integer32"
_PnniDTLEntryIndex_Object = MibTableColumn
pnniDTLEntryIndex = _PnniDTLEntryIndex_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 3, 1, 2),
    _PnniDTLEntryIndex_Type()
)
pnniDTLEntryIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pnniDTLEntryIndex.setStatus("current")
if mibBuilder.loadTexts:
    pnniDTLEntryIndex.setDescription("The index in the current DTL stack of this entry.")
_PnniDTLNodeId_Type = PnniNodeId
_PnniDTLNodeId_Object = MibTableColumn
pnniDTLNodeId = _PnniDTLNodeId_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 3, 1, 3),
    _PnniDTLNodeId_Type()
)
pnniDTLNodeId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniDTLNodeId.setStatus("current")
if mibBuilder.loadTexts:
    pnniDTLNodeId.setDescription("The node which is this hop in the DTL stack.")
_PnniDTLPortId_Type = PnniPortId
_PnniDTLPortId_Object = MibTableColumn
pnniDTLPortId = _PnniDTLPortId_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 3, 1, 4),
    _PnniDTLPortId_Type()
)
pnniDTLPortId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniDTLPortId.setStatus("current")
if mibBuilder.loadTexts:
    pnniDTLPortId.setDescription("The port from the pnniDTLNodeId to use as the exit. If the DTL stack does not care, this is coded as zero.")


class _PnniDTLLinkType_Type(Integer32):
    """Custom type pnniDTLLinkType based on Integer32"""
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
        *(("invalid", 1),
          ("horizontal", 2),
          ("uplink", 3),
          ("last", 4))
    )


_PnniDTLLinkType_Type.__name__ = "Integer32"
_PnniDTLLinkType_Object = MibTableColumn
pnniDTLLinkType = _PnniDTLLinkType_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 3, 1, 5),
    _PnniDTLLinkType_Type()
)
pnniDTLLinkType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniDTLLinkType.setStatus("current")
if mibBuilder.loadTexts:
    pnniDTLLinkType.setDescription("The type of link out from this node (pnniDTLNodeId). This is well defined even if the specific port is not specified.")
_PnniDTLStatus_Type = RowStatus
_PnniDTLStatus_Object = MibTableColumn
pnniDTLStatus = _PnniDTLStatus_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 3, 1, 6),
    _PnniDTLStatus_Type()
)
pnniDTLStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniDTLStatus.setStatus("current")
if mibBuilder.loadTexts:
    pnniDTLStatus.setDescription("The row status variable, used according to row installation and removal conventions.")
_PnniRouteAddrTable_Object = MibTable
pnniRouteAddrTable = _PnniRouteAddrTable_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 4)
)
if mibBuilder.loadTexts:
    pnniRouteAddrTable.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteAddrTable.setReference("ATM Forum PNNI 1.0 Section 5.8.1.3")
if mibBuilder.loadTexts:
    pnniRouteAddrTable.setDescription("A table containing all the attributes necessary to determine what the PNNI entity believes is reachable in terms of ATM End System Addresses and to determine which nodes are advertising this reachability. This table is also used to configure static routes to reachable address prefixes. The local node index that received the reachability information, reachable address, address prefix length, and an index that distinguishes between multiple listings of connectivity to a given address prefix from a given local node are combined to form an instance ID for this object.")
_PnniRouteAddrEntry_Object = MibTableRow
pnniRouteAddrEntry = _PnniRouteAddrEntry_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 4, 1)
)
pnniRouteAddrEntry.setIndexNames(
    (0, "PNNI-MIB", "pnniNodeIndex"),
    (0, "PNNI-MIB", "pnniRouteAddrAddress"),
    (0, "PNNI-MIB", "pnniRouteAddrPrefixLength"),
    (0, "PNNI-MIB", "pnniRouteAddrIndex"),
)
if mibBuilder.loadTexts:
    pnniRouteAddrEntry.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteAddrEntry.setReference("ATM Forum PNNI 1.0 Section 5.8.1.3")
if mibBuilder.loadTexts:
    pnniRouteAddrEntry.setDescription("An entry in the table, containing information about a reachable address prefix.")
_PnniRouteAddrAddress_Type = AtmAddrPrefix
_PnniRouteAddrAddress_Object = MibTableColumn
pnniRouteAddrAddress = _PnniRouteAddrAddress_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 4, 1, 1),
    _PnniRouteAddrAddress_Type()
)
pnniRouteAddrAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pnniRouteAddrAddress.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteAddrAddress.setDescription("The value of the ATM End System Address prefix.")
_PnniRouteAddrPrefixLength_Type = PnniPrefixLength
_PnniRouteAddrPrefixLength_Object = MibTableColumn
pnniRouteAddrPrefixLength = _PnniRouteAddrPrefixLength_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 4, 1, 2),
    _PnniRouteAddrPrefixLength_Type()
)
pnniRouteAddrPrefixLength.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pnniRouteAddrPrefixLength.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteAddrPrefixLength.setDescription("The prefix length to be applied to the ATM End System Address prefix.")


class _PnniRouteAddrIndex_Type(Integer32):
    """Custom type pnniRouteAddrIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_PnniRouteAddrIndex_Type.__name__ = "Integer32"
_PnniRouteAddrIndex_Object = MibTableColumn
pnniRouteAddrIndex = _PnniRouteAddrIndex_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 4, 1, 3),
    _PnniRouteAddrIndex_Type()
)
pnniRouteAddrIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pnniRouteAddrIndex.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteAddrIndex.setDescription("An index into the set of listings of connectivity to a given address prefix from a given local node.")
_PnniRouteAddrIfIndex_Type = InterfaceIndex
_PnniRouteAddrIfIndex_Object = MibTableColumn
pnniRouteAddrIfIndex = _PnniRouteAddrIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 4, 1, 4),
    _PnniRouteAddrIfIndex_Type()
)
pnniRouteAddrIfIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniRouteAddrIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteAddrIfIndex.setDescription("The local interface over which the reachable address can be reached. The value zero indicates an unknown interface or reachability through a remote node. This object may only have a non-zero value if the value of the corresponding instance of pnniRouteAddrProto is other than 'pnni', pnniRouteAddrType is other than 'reject', and the node identified by pnniRouteAddrAdvertisingNodeId is instantiated within this switching system.")
_PnniRouteAddrAdvertisingNodeId_Type = PnniNodeId
_PnniRouteAddrAdvertisingNodeId_Object = MibTableColumn
pnniRouteAddrAdvertisingNodeId = _PnniRouteAddrAdvertisingNodeId_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 4, 1, 5),
    _PnniRouteAddrAdvertisingNodeId_Type()
)
pnniRouteAddrAdvertisingNodeId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniRouteAddrAdvertisingNodeId.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteAddrAdvertisingNodeId.setDescription("The node ID of a node advertising reachability to the address prefix. If the local node index is zero, then the advertising node ID must be set to all zeros.")


class _PnniRouteAddrAdvertisedPortId_Type(PnniPortId):
    """Custom type pnniRouteAddrAdvertisedPortId based on PnniPortId"""
    defaultValue = 0


_PnniRouteAddrAdvertisedPortId_Type.__name__ = "PnniPortId"
_PnniRouteAddrAdvertisedPortId_Object = MibTableColumn
pnniRouteAddrAdvertisedPortId = _PnniRouteAddrAdvertisedPortId_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 4, 1, 6),
    _PnniRouteAddrAdvertisedPortId_Type()
)
pnniRouteAddrAdvertisedPortId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniRouteAddrAdvertisedPortId.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteAddrAdvertisedPortId.setDescription("The port identifier used from the advertising node to reach the given address prefix.")


class _PnniRouteAddrType_Type(Integer32):
    """Custom type pnniRouteAddrType based on Integer32"""
    defaultValue = 4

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
          ("reject", 2),
          ("internal", 3),
          ("exterior", 4))
    )


_PnniRouteAddrType_Type.__name__ = "Integer32"
_PnniRouteAddrType_Object = MibTableColumn
pnniRouteAddrType = _PnniRouteAddrType_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 4, 1, 7),
    _PnniRouteAddrType_Type()
)
pnniRouteAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniRouteAddrType.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteAddrType.setReference("ATM Forum PNNI 1.0 Section 5.8.1.3")
if mibBuilder.loadTexts:
    pnniRouteAddrType.setDescription("The type (e.g. internal or exterior) of reachability from the advertising node to the address prefix. Reject(2) refers to an address prefix which, if matched, indicates that the message should be discarded as unreachable. This is used in some protocols as a means of correctly aggregating routes.")


class _PnniRouteAddrProto_Type(Integer32):
    """Custom type pnniRouteAddrProto based on Integer32"""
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
          ("local", 2),
          ("mgmt", 3),
          ("pnni", 4))
    )


_PnniRouteAddrProto_Type.__name__ = "Integer32"
_PnniRouteAddrProto_Object = MibTableColumn
pnniRouteAddrProto = _PnniRouteAddrProto_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 4, 1, 8),
    _PnniRouteAddrProto_Type()
)
pnniRouteAddrProto.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniRouteAddrProto.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteAddrProto.setDescription("The routing mechanism via which the connectivity from the advertising node to the reachable address prefix was learned.")
_PnniRouteAddrPnniScope_Type = PnniLevel
_PnniRouteAddrPnniScope_Object = MibTableColumn
pnniRouteAddrPnniScope = _PnniRouteAddrPnniScope_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 4, 1, 9),
    _PnniRouteAddrPnniScope_Type()
)
pnniRouteAddrPnniScope.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniRouteAddrPnniScope.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteAddrPnniScope.setReference("ATM Forum PNNI 1.0 Sections 5.3.6, 5.9.1")
if mibBuilder.loadTexts:
    pnniRouteAddrPnniScope.setDescription("The PNNI scope of advertisement (i.e. level of PNNI hierarchy) of the reachability from the advertising node to the address prefix.")
_PnniRouteAddrVPCapability_Type = TruthValue
_PnniRouteAddrVPCapability_Object = MibTableColumn
pnniRouteAddrVPCapability = _PnniRouteAddrVPCapability_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 4, 1, 10),
    _PnniRouteAddrVPCapability_Type()
)
pnniRouteAddrVPCapability.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniRouteAddrVPCapability.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteAddrVPCapability.setReference("ATM Forum PNNI 1.0 Section 5.14.9.1 Table 5-34")
if mibBuilder.loadTexts:
    pnniRouteAddrVPCapability.setDescription("Indicates whether VPCs can be established from the advertising node to the reachable address prefix.")


class _PnniRouteAddrMetricsTag_Type(PnniMetricsTag):
    """Custom type pnniRouteAddrMetricsTag based on PnniMetricsTag"""
    defaultValue = 0


_PnniRouteAddrMetricsTag_Type.__name__ = "PnniMetricsTag"
_PnniRouteAddrMetricsTag_Object = MibTableColumn
pnniRouteAddrMetricsTag = _PnniRouteAddrMetricsTag_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 4, 1, 11),
    _PnniRouteAddrMetricsTag_Type()
)
pnniRouteAddrMetricsTag.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniRouteAddrMetricsTag.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteAddrMetricsTag.setDescription("The index into the pnniMetricsTable for the traffic parameter values that apply for the connectivity from the advertising node to the reachable address prefix. There will be one or more entries in the pnniMetricsTable whose first instance identifier matches the value of this variable. If there are no parameters associated with this reachable address prefix then the distinguished value zero is used.")
_PnniRouteAddrPtseId_Type = Unsigned32
_PnniRouteAddrPtseId_Object = MibTableColumn
pnniRouteAddrPtseId = _PnniRouteAddrPtseId_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 4, 1, 12),
    _PnniRouteAddrPtseId_Type()
)
pnniRouteAddrPtseId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniRouteAddrPtseId.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteAddrPtseId.setReference("ATM Forum PNNI 1.0 Section 5.8.2")
if mibBuilder.loadTexts:
    pnniRouteAddrPtseId.setDescription("For reachable addresses learned via PNNI, this attribute contains the value of the PTSE Identifier for the PTSE being originated by the originating node which contains the information group(s) describing the reachable address. For reachable addresses learned by means other than PNNI, this attribute is set to zero.")


class _PnniRouteAddrOriginateAdvertisement_Type(TruthValue):
    """Custom type pnniRouteAddrOriginateAdvertisement based on TruthValue"""
    defaultValue = 1


_PnniRouteAddrOriginateAdvertisement_Type.__name__ = "TruthValue"
_PnniRouteAddrOriginateAdvertisement_Object = MibTableColumn
pnniRouteAddrOriginateAdvertisement = _PnniRouteAddrOriginateAdvertisement_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 4, 1, 13),
    _PnniRouteAddrOriginateAdvertisement_Type()
)
pnniRouteAddrOriginateAdvertisement.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniRouteAddrOriginateAdvertisement.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteAddrOriginateAdvertisement.setDescription("Whether or not the reachable address specified by this entry is to be advertised by the local node into its PNNI routing domain. This object may only take on the value 'true' when the value of the corresponding instance of pnniRouteAddrProto is other than 'pnni'.")


class _PnniRouteAddrInfo_Type(ObjectIdentifier):
    """Custom type pnniRouteAddrInfo based on ObjectIdentifier"""
    defaultValue = (0, 0)


_PnniRouteAddrInfo_Type.__name__ = "ObjectIdentifier"
_PnniRouteAddrInfo_Object = MibTableColumn
pnniRouteAddrInfo = _PnniRouteAddrInfo_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 4, 1, 14),
    _PnniRouteAddrInfo_Type()
)
pnniRouteAddrInfo.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniRouteAddrInfo.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteAddrInfo.setDescription("A reference to MIB definitions specific to the particular routing protocol which is responsible for this reachable address prefix, as determined by the value specified in the route's pnniRouteAddrProto value. If this information is not present, its value should be set to the OBJECT IDENTIFIER zeroDotZero.")


class _PnniRouteAddrOperStatus_Type(Integer32):
    """Custom type pnniRouteAddrOperStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("inactive", 1),
          ("active", 2),
          ("advertised", 3))
    )


_PnniRouteAddrOperStatus_Type.__name__ = "Integer32"
_PnniRouteAddrOperStatus_Object = MibTableColumn
pnniRouteAddrOperStatus = _PnniRouteAddrOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 4, 1, 15),
    _PnniRouteAddrOperStatus_Type()
)
pnniRouteAddrOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniRouteAddrOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteAddrOperStatus.setDescription("Indicates whether the reachable address prefix is operationally valid and whether it is being advertised by this node.")
_PnniRouteAddrTimeStamp_Type = TimeStamp
_PnniRouteAddrTimeStamp_Object = MibTableColumn
pnniRouteAddrTimeStamp = _PnniRouteAddrTimeStamp_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 4, 1, 16),
    _PnniRouteAddrTimeStamp_Type()
)
pnniRouteAddrTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniRouteAddrTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteAddrTimeStamp.setDescription("Indicates when the connectivity from the advertising node to the reachable address prefix became known to the local node.")
_PnniRouteAddrRowStatus_Type = RowStatus
_PnniRouteAddrRowStatus_Object = MibTableColumn
pnniRouteAddrRowStatus = _PnniRouteAddrRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 4, 1, 17),
    _PnniRouteAddrRowStatus_Type()
)
pnniRouteAddrRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniRouteAddrRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteAddrRowStatus.setDescription("To create, delete, activate and de-activate a reachable address prefix.")
_PnniRouteTnsTable_Object = MibTable
pnniRouteTnsTable = _PnniRouteTnsTable_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 5)
)
if mibBuilder.loadTexts:
    pnniRouteTnsTable.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteTnsTable.setReference("ATM Forum PNNI 1.0 Section 5.8.1.3.2")
if mibBuilder.loadTexts:
    pnniRouteTnsTable.setDescription("A table containing all the attributes necessary to determine what transit networks the PNNI entity believes are reachable and to determine which nodes are advertising this reachability. This table is also used to add static routes to reachable transit networks. The local node index which received the reachability information, type of network identification, network identification plan, transit network identifier, and an index that distinguishes between multiple listings of connectivity to a given transit network from a given local node are combined to form an instance ID for this object.")
_PnniRouteTnsEntry_Object = MibTableRow
pnniRouteTnsEntry = _PnniRouteTnsEntry_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 5, 1)
)
pnniRouteTnsEntry.setIndexNames(
    (0, "PNNI-MIB", "pnniNodeIndex"),
    (0, "PNNI-MIB", "pnniRouteTnsType"),
    (0, "PNNI-MIB", "pnniRouteTnsPlan"),
    (0, "PNNI-MIB", "pnniRouteTnsId"),
    (0, "PNNI-MIB", "pnniRouteTnsIndex"),
)
if mibBuilder.loadTexts:
    pnniRouteTnsEntry.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteTnsEntry.setReference("ATM Forum PNNI 1.0 Section 5.8.1.3.2")
if mibBuilder.loadTexts:
    pnniRouteTnsEntry.setDescription("An entry in the table, containing information about a reachable transit network.")
_PnniRouteTnsType_Type = TnsType
_PnniRouteTnsType_Object = MibTableColumn
pnniRouteTnsType = _PnniRouteTnsType_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 5, 1, 1),
    _PnniRouteTnsType_Type()
)
pnniRouteTnsType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pnniRouteTnsType.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteTnsType.setDescription("The type of network identification used for this transit network.")
_PnniRouteTnsPlan_Type = TnsPlan
_PnniRouteTnsPlan_Object = MibTableColumn
pnniRouteTnsPlan = _PnniRouteTnsPlan_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 5, 1, 2),
    _PnniRouteTnsPlan_Type()
)
pnniRouteTnsPlan.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pnniRouteTnsPlan.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteTnsPlan.setDescription("The network identification plan according to which network identification has been assigned.")
_PnniRouteTnsId_Type = DisplayString
_PnniRouteTnsId_Object = MibTableColumn
pnniRouteTnsId = _PnniRouteTnsId_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 5, 1, 3),
    _PnniRouteTnsId_Type()
)
pnniRouteTnsId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pnniRouteTnsId.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteTnsId.setDescription("The value of the transit network identifier.")


class _PnniRouteTnsIndex_Type(Integer32):
    """Custom type pnniRouteTnsIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_PnniRouteTnsIndex_Type.__name__ = "Integer32"
_PnniRouteTnsIndex_Object = MibTableColumn
pnniRouteTnsIndex = _PnniRouteTnsIndex_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 5, 1, 4),
    _PnniRouteTnsIndex_Type()
)
pnniRouteTnsIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pnniRouteTnsIndex.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteTnsIndex.setDescription("An index into the set of listings of connectivity to a given transit network from a given local node.")
_PnniRouteTnsIfIndex_Type = InterfaceIndex
_PnniRouteTnsIfIndex_Object = MibTableColumn
pnniRouteTnsIfIndex = _PnniRouteTnsIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 5, 1, 5),
    _PnniRouteTnsIfIndex_Type()
)
pnniRouteTnsIfIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniRouteTnsIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteTnsIfIndex.setDescription("The local interface over which the transit network can be reached. The value zero indicates an unknown interface or reachability through a remote node. This object may only have a non-zero value if the value of the corresponding instance of pnniRouteTnsProto is other than 'pnni' and the node identified by pnniRouteTnsAdvertisingNodeId is instantiated within this switching system.")
_PnniRouteTnsAdvertisingNodeId_Type = PnniNodeId
_PnniRouteTnsAdvertisingNodeId_Object = MibTableColumn
pnniRouteTnsAdvertisingNodeId = _PnniRouteTnsAdvertisingNodeId_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 5, 1, 6),
    _PnniRouteTnsAdvertisingNodeId_Type()
)
pnniRouteTnsAdvertisingNodeId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniRouteTnsAdvertisingNodeId.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteTnsAdvertisingNodeId.setDescription("The node ID of a node advertising reachability to the transit network. If the local node index is zero, then the advertising node ID must also be set to zero.")


class _PnniRouteTnsAdvertisedPortId_Type(PnniPortId):
    """Custom type pnniRouteTnsAdvertisedPortId based on PnniPortId"""
    defaultValue = 0


_PnniRouteTnsAdvertisedPortId_Type.__name__ = "PnniPortId"
_PnniRouteTnsAdvertisedPortId_Object = MibTableColumn
pnniRouteTnsAdvertisedPortId = _PnniRouteTnsAdvertisedPortId_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 5, 1, 7),
    _PnniRouteTnsAdvertisedPortId_Type()
)
pnniRouteTnsAdvertisedPortId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniRouteTnsAdvertisedPortId.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteTnsAdvertisedPortId.setDescription("The port identifier used from the advertising node to reach the given transit network.")


class _PnniRouteTnsRouteType_Type(Integer32):
    """Custom type pnniRouteTnsRouteType based on Integer32"""
    defaultValue = 4

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              4)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("exterior", 4))
    )


_PnniRouteTnsRouteType_Type.__name__ = "Integer32"
_PnniRouteTnsRouteType_Object = MibTableColumn
pnniRouteTnsRouteType = _PnniRouteTnsRouteType_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 5, 1, 8),
    _PnniRouteTnsRouteType_Type()
)
pnniRouteTnsRouteType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniRouteTnsRouteType.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteTnsRouteType.setReference("ATM Forum PNNI 1.0 Section 5.8.1.3")
if mibBuilder.loadTexts:
    pnniRouteTnsRouteType.setDescription("The type (e.g. exterior or other) of reachability from the advertising node to the transit network.")


class _PnniRouteTnsProto_Type(Integer32):
    """Custom type pnniRouteTnsProto based on Integer32"""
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
          ("local", 2),
          ("mgmt", 3),
          ("pnni", 4))
    )


_PnniRouteTnsProto_Type.__name__ = "Integer32"
_PnniRouteTnsProto_Object = MibTableColumn
pnniRouteTnsProto = _PnniRouteTnsProto_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 5, 1, 9),
    _PnniRouteTnsProto_Type()
)
pnniRouteTnsProto.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniRouteTnsProto.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteTnsProto.setDescription("The routing mechanism via which the connectivity from the advertising node to the transit network was learned.")
_PnniRouteTnsPnniScope_Type = PnniLevel
_PnniRouteTnsPnniScope_Object = MibTableColumn
pnniRouteTnsPnniScope = _PnniRouteTnsPnniScope_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 5, 1, 10),
    _PnniRouteTnsPnniScope_Type()
)
pnniRouteTnsPnniScope.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniRouteTnsPnniScope.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteTnsPnniScope.setReference("ATM Forum PNNI 1.0 Section 5.3.6")
if mibBuilder.loadTexts:
    pnniRouteTnsPnniScope.setDescription("The PNNI scope of advertisement (i.e. level of PNNI hierarchy) of the reachability from the advertising node to the transit network.")
_PnniRouteTnsVPCapability_Type = TruthValue
_PnniRouteTnsVPCapability_Object = MibTableColumn
pnniRouteTnsVPCapability = _PnniRouteTnsVPCapability_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 5, 1, 11),
    _PnniRouteTnsVPCapability_Type()
)
pnniRouteTnsVPCapability.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniRouteTnsVPCapability.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteTnsVPCapability.setReference("ATM Forum PNNI 1.0 Section 5.14.9.1 Table 5-34")
if mibBuilder.loadTexts:
    pnniRouteTnsVPCapability.setDescription("Indicates whether VPCs can be established from the advertising node to the reachable transit network.")


class _PnniRouteTnsMetricsTag_Type(PnniMetricsTag):
    """Custom type pnniRouteTnsMetricsTag based on PnniMetricsTag"""
    defaultValue = 0


_PnniRouteTnsMetricsTag_Type.__name__ = "PnniMetricsTag"
_PnniRouteTnsMetricsTag_Object = MibTableColumn
pnniRouteTnsMetricsTag = _PnniRouteTnsMetricsTag_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 5, 1, 12),
    _PnniRouteTnsMetricsTag_Type()
)
pnniRouteTnsMetricsTag.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniRouteTnsMetricsTag.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteTnsMetricsTag.setDescription("The index into the pnniMetricsTable for the traffic parameter values that apply for the connectivity from the advertising node to the transit network. There will be one or more entries in the pnniMetricsTable whose first instance identifier matches the value of this variable. If there are no parameters associated with this transit network then the distinguished value zero is used.")
_PnniRouteTnsPtseId_Type = Unsigned32
_PnniRouteTnsPtseId_Object = MibTableColumn
pnniRouteTnsPtseId = _PnniRouteTnsPtseId_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 5, 1, 13),
    _PnniRouteTnsPtseId_Type()
)
pnniRouteTnsPtseId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniRouteTnsPtseId.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteTnsPtseId.setReference("ATM Forum PNNI 1.0 Section 5.8.2")
if mibBuilder.loadTexts:
    pnniRouteTnsPtseId.setDescription("For reachable transit networks learned via PNNI, this attribute contains the value of the PTSE Identifier for the PTSE being originated by the originating node which contains the information group(s) describing the transit network. For reachable transit networks learned by means other than PNNI, this attribute is set to zero.")


class _PnniRouteTnsOriginateAdvertisement_Type(TruthValue):
    """Custom type pnniRouteTnsOriginateAdvertisement based on TruthValue"""
    defaultValue = 1


_PnniRouteTnsOriginateAdvertisement_Type.__name__ = "TruthValue"
_PnniRouteTnsOriginateAdvertisement_Object = MibTableColumn
pnniRouteTnsOriginateAdvertisement = _PnniRouteTnsOriginateAdvertisement_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 5, 1, 14),
    _PnniRouteTnsOriginateAdvertisement_Type()
)
pnniRouteTnsOriginateAdvertisement.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniRouteTnsOriginateAdvertisement.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteTnsOriginateAdvertisement.setDescription("Whether or not the transit network specified by this entry is to be advertised by the local node into its PNNI routing domain. This object may only take on the value 'true' when the value of the corresponding instance of pnniRouteNodeProto is other than 'pnni'.")


class _PnniRouteTnsInfo_Type(ObjectIdentifier):
    """Custom type pnniRouteTnsInfo based on ObjectIdentifier"""
    defaultValue = (0, 0)


_PnniRouteTnsInfo_Type.__name__ = "ObjectIdentifier"
_PnniRouteTnsInfo_Object = MibTableColumn
pnniRouteTnsInfo = _PnniRouteTnsInfo_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 5, 1, 15),
    _PnniRouteTnsInfo_Type()
)
pnniRouteTnsInfo.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniRouteTnsInfo.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteTnsInfo.setDescription("A reference to MIB definitions specific to the particular routing protocol which is responsible for this transit network, as determined by the value specified in the route's pnniRouteTnsProto value. If this information is not present, its value should be set to the OBJECT IDENTIFIER zeroDotZero.")


class _PnniRouteTnsOperStatus_Type(Integer32):
    """Custom type pnniRouteTnsOperStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("inactive", 1),
          ("active", 2),
          ("advertised", 3))
    )


_PnniRouteTnsOperStatus_Type.__name__ = "Integer32"
_PnniRouteTnsOperStatus_Object = MibTableColumn
pnniRouteTnsOperStatus = _PnniRouteTnsOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 5, 1, 16),
    _PnniRouteTnsOperStatus_Type()
)
pnniRouteTnsOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniRouteTnsOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteTnsOperStatus.setDescription("Indicates whether the reachable transit network is operationally valid and whether it is being advertised by this node.")
_PnniRouteTnsTimeStamp_Type = TimeStamp
_PnniRouteTnsTimeStamp_Object = MibTableColumn
pnniRouteTnsTimeStamp = _PnniRouteTnsTimeStamp_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 5, 1, 17),
    _PnniRouteTnsTimeStamp_Type()
)
pnniRouteTnsTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniRouteTnsTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteTnsTimeStamp.setDescription("Indicates how long the connectivity from the advertising node to the reachable transit network has been known to the local node.")
_PnniRouteTnsRowStatus_Type = RowStatus
_PnniRouteTnsRowStatus_Object = MibTableColumn
pnniRouteTnsRowStatus = _PnniRouteTnsRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 19, 5, 1, 18),
    _PnniRouteTnsRowStatus_Type()
)
pnniRouteTnsRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniRouteTnsRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteTnsRowStatus.setDescription("To create, delete, activate and de-activate a reachable transit network.")
_PnniSummaryAddressTable_Object = MibTable
pnniSummaryAddressTable = _PnniSummaryAddressTable_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 20)
)
if mibBuilder.loadTexts:
    pnniSummaryAddressTable.setStatus("current")
if mibBuilder.loadTexts:
    pnniSummaryAddressTable.setReference("ATM Forum PNNI 1.0 Section 5.9.2")
if mibBuilder.loadTexts:
    pnniSummaryAddressTable.setDescription("A list of the summary address prefixes that may be advertised by the specified logical PNNI entity.")
_PnniSummaryAddressEntry_Object = MibTableRow
pnniSummaryAddressEntry = _PnniSummaryAddressEntry_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 20, 1)
)
pnniSummaryAddressEntry.setIndexNames(
    (0, "PNNI-MIB", "pnniNodeIndex"),
    (0, "PNNI-MIB", "pnniSummaryAddressType"),
    (0, "PNNI-MIB", "pnniSummaryAddressAddress"),
    (0, "PNNI-MIB", "pnniSummaryAddressPrefixLength"),
)
if mibBuilder.loadTexts:
    pnniSummaryAddressEntry.setStatus("current")
if mibBuilder.loadTexts:
    pnniSummaryAddressEntry.setReference("ATM Forum PNNI 1.0 Section 5.9.2")
if mibBuilder.loadTexts:
    pnniSummaryAddressEntry.setDescription("An entry in the table, containing summary address prefix information in this switching system.")


class _PnniSummaryAddressType_Type(Integer32):
    """Custom type pnniSummaryAddressType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("internal", 1),
          ("exterior", 2))
    )


_PnniSummaryAddressType_Type.__name__ = "Integer32"
_PnniSummaryAddressType_Object = MibTableColumn
pnniSummaryAddressType = _PnniSummaryAddressType_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 20, 1, 1),
    _PnniSummaryAddressType_Type()
)
pnniSummaryAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pnniSummaryAddressType.setStatus("current")
if mibBuilder.loadTexts:
    pnniSummaryAddressType.setDescription("The type (e.g. internal or exterior) of summary being described.")
_PnniSummaryAddressAddress_Type = AtmAddrPrefix
_PnniSummaryAddressAddress_Object = MibTableColumn
pnniSummaryAddressAddress = _PnniSummaryAddressAddress_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 20, 1, 2),
    _PnniSummaryAddressAddress_Type()
)
pnniSummaryAddressAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pnniSummaryAddressAddress.setStatus("current")
if mibBuilder.loadTexts:
    pnniSummaryAddressAddress.setDescription("The ATM End System Address prefix for the summary.")
_PnniSummaryAddressPrefixLength_Type = PnniPrefixLength
_PnniSummaryAddressPrefixLength_Object = MibTableColumn
pnniSummaryAddressPrefixLength = _PnniSummaryAddressPrefixLength_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 20, 1, 3),
    _PnniSummaryAddressPrefixLength_Type()
)
pnniSummaryAddressPrefixLength.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pnniSummaryAddressPrefixLength.setStatus("current")
if mibBuilder.loadTexts:
    pnniSummaryAddressPrefixLength.setDescription("The prefix length for the summary.")


class _PnniSummaryAddressSuppress_Type(TruthValue):
    """Custom type pnniSummaryAddressSuppress based on TruthValue"""
    defaultValue = 2


_PnniSummaryAddressSuppress_Type.__name__ = "TruthValue"
_PnniSummaryAddressSuppress_Object = MibTableColumn
pnniSummaryAddressSuppress = _PnniSummaryAddressSuppress_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 20, 1, 4),
    _PnniSummaryAddressSuppress_Type()
)
pnniSummaryAddressSuppress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniSummaryAddressSuppress.setStatus("current")
if mibBuilder.loadTexts:
    pnniSummaryAddressSuppress.setDescription("Determines what is done with addresses that are being summarized by the instance. The default value (e.g. false) will indicate that the summary should propagate into the peer group. Network Management will be able to set the value of this attribute to `suppress' (e.g. true), which suppresses the summary and any reachable addresses it summarizes from being advertised into the peer group.")


class _PnniSummaryAddressState_Type(Integer32):
    """Custom type pnniSummaryAddressState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("advertising", 1),
          ("suppressing", 2),
          ("inactive", 3))
    )


_PnniSummaryAddressState_Type.__name__ = "Integer32"
_PnniSummaryAddressState_Object = MibTableColumn
pnniSummaryAddressState = _PnniSummaryAddressState_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 20, 1, 5),
    _PnniSummaryAddressState_Type()
)
pnniSummaryAddressState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pnniSummaryAddressState.setStatus("current")
if mibBuilder.loadTexts:
    pnniSummaryAddressState.setDescription("Indicates whether the summary is currently being advertised by the node within the local switching system into its peer group.")
_PnniSummaryAddressRowStatus_Type = RowStatus
_PnniSummaryAddressRowStatus_Object = MibTableColumn
pnniSummaryAddressRowStatus = _PnniSummaryAddressRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 1, 20, 1, 6),
    _PnniSummaryAddressRowStatus_Type()
)
pnniSummaryAddressRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pnniSummaryAddressRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    pnniSummaryAddressRowStatus.setDescription("To create, delete, activate and de-activate a summary.")
_PnniMIBConformance_ObjectIdentity = ObjectIdentity
pnniMIBConformance = _PnniMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 2)
)
_PnniMIBCompliances_ObjectIdentity = ObjectIdentity
pnniMIBCompliances = _PnniMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 2, 1)
)
_PnniMIBGroups_ObjectIdentity = ObjectIdentity
pnniMIBGroups = _PnniMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 2, 2)
)
pnniNodeEntry.registerAugmentions(
    ("PNNI-MIB",
     "pnniNodePglEntry")
)
pnniNodePglEntry.setIndexNames(*pnniNodeEntry.getIndexNames())
pnniNodeEntry.registerAugmentions(
    ("PNNI-MIB",
     "pnniNodeTimerEntry")
)
pnniNodeTimerEntry.setIndexNames(*pnniNodeEntry.getIndexNames())
pnniNodeEntry.registerAugmentions(
    ("PNNI-MIB",
     "pnniNodeSvccEntry")
)
pnniNodeSvccEntry.setIndexNames(*pnniNodeEntry.getIndexNames())
pnniNodeEntry.registerAugmentions(
    ("PNNI-MIB",
     "pnniScopeMappingEntry")
)
pnniScopeMappingEntry.setIndexNames(*pnniNodeEntry.getIndexNames())

# Managed Objects groups

pnniGeneralMinGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 2, 2, 1)
)
pnniGeneralMinGroup.setObjects(
      *(("PNNI-MIB", "pnniHighestVersion"),
        ("PNNI-MIB", "pnniLowestVersion"),
        ("PNNI-MIB", "pnniDtlCountOriginator"),
        ("PNNI-MIB", "pnniCrankbackCountOriginator"),
        ("PNNI-MIB", "pnniAltRouteCountOriginator"),
        ("PNNI-MIB", "pnniRouteFailCountOriginator"),
        ("PNNI-MIB", "pnniRouteFailUnreachableOriginator"))
)
if mibBuilder.loadTexts:
    pnniGeneralMinGroup.setStatus("current")
if mibBuilder.loadTexts:
    pnniGeneralMinGroup.setDescription("A collection of general PNNI objects required for management of a minimum function switching system.")

pnniGeneralBorderGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 2, 2, 2)
)
pnniGeneralBorderGroup.setObjects(
      *(("PNNI-MIB", "pnniDtlCountBorder"),
        ("PNNI-MIB", "pnniCrankbackCountBorder"),
        ("PNNI-MIB", "pnniAltRouteCountBorder"),
        ("PNNI-MIB", "pnniRouteFailCountBorder"),
        ("PNNI-MIB", "pnniRouteFailUnreachableBorder"))
)
if mibBuilder.loadTexts:
    pnniGeneralBorderGroup.setStatus("current")
if mibBuilder.loadTexts:
    pnniGeneralBorderGroup.setDescription("A collection of general PNNI objects required for management of a border node.")

pnniNodeMinGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 2, 2, 3)
)
pnniNodeMinGroup.setObjects(
      *(("PNNI-MIB", "pnniNodeLevel"),
        ("PNNI-MIB", "pnniNodeId"),
        ("PNNI-MIB", "pnniNodeLowest"),
        ("PNNI-MIB", "pnniNodeAdminStatus"),
        ("PNNI-MIB", "pnniNodeOperStatus"),
        ("PNNI-MIB", "pnniNodeDomainName"),
        ("PNNI-MIB", "pnniNodeAtmAddress"),
        ("PNNI-MIB", "pnniNodePeerGroupId"),
        ("PNNI-MIB", "pnniNodeRestrictedTransit"),
        ("PNNI-MIB", "pnniNodeComplexRep"),
        ("PNNI-MIB", "pnniNodeRestrictedBranching"),
        ("PNNI-MIB", "pnniNodeDatabaseOverload"),
        ("PNNI-MIB", "pnniNodePtses"),
        ("PNNI-MIB", "pnniNodeRowStatus"))
)
if mibBuilder.loadTexts:
    pnniNodeMinGroup.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodeMinGroup.setDescription("A collection of per node PNNI objects required for management of a minimum function switching system.")

pnniNodePglMinGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 2, 2, 4)
)
pnniNodePglMinGroup.setObjects(
      *(("PNNI-MIB", "pnniNodePglLeadershipPriority"),
        ("PNNI-MIB", "pnniNodePglInitTime"),
        ("PNNI-MIB", "pnniNodePglReelectTime"),
        ("PNNI-MIB", "pnniNodePglState"),
        ("PNNI-MIB", "pnniNodePreferredPgl"),
        ("PNNI-MIB", "pnniNodePeerGroupLeader"),
        ("PNNI-MIB", "pnniNodePglTimeStamp"),
        ("PNNI-MIB", "pnniNodeActiveParentNodeId"))
)
if mibBuilder.loadTexts:
    pnniNodePglMinGroup.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodePglMinGroup.setDescription("A collection of per node PGL election related PNNI objects required for management of a minimum function switching system.")

pnniNodePglLgnGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 2, 2, 5)
)
pnniNodePglLgnGroup.setObjects(
      *(("PNNI-MIB", "pnniNodeCfgParentNodeIndex"),
        ("PNNI-MIB", "pnniNodePglOverrideDelay"))
)
if mibBuilder.loadTexts:
    pnniNodePglLgnGroup.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodePglLgnGroup.setDescription("A collection of per node PGL election related PNNI objects required for management of a PGL/LGN capable switching system.")

pnniNodeTimerMinGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 2, 2, 6)
)
pnniNodeTimerMinGroup.setObjects(
      *(("PNNI-MIB", "pnniNodePtseHolddown"),
        ("PNNI-MIB", "pnniNodeHelloHolddown"),
        ("PNNI-MIB", "pnniNodeHelloInterval"),
        ("PNNI-MIB", "pnniNodeHelloInactivityFactor"),
        ("PNNI-MIB", "pnniNodePtseRefreshInterval"),
        ("PNNI-MIB", "pnniNodePtseLifetimeFactor"),
        ("PNNI-MIB", "pnniNodeRxmtInterval"),
        ("PNNI-MIB", "pnniNodePeerDelayedAckInterval"),
        ("PNNI-MIB", "pnniNodeAvcrPm"),
        ("PNNI-MIB", "pnniNodeAvcrMt"),
        ("PNNI-MIB", "pnniNodeCdvPm"),
        ("PNNI-MIB", "pnniNodeCtdPm"))
)
if mibBuilder.loadTexts:
    pnniNodeTimerMinGroup.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodeTimerMinGroup.setDescription("A collection of per node PNNI objects required for management of timers and significant change thresholds in a minimum function switching system.")

pnniNodeTimerLgnGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 2, 2, 7)
)
pnniNodeTimerLgnGroup.setObjects(
    ("PNNI-MIB", "pnniNodeHlinkInact")
)
if mibBuilder.loadTexts:
    pnniNodeTimerLgnGroup.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodeTimerLgnGroup.setDescription("A collection of per node PNNI objects required for management of timers in a PGL/LGN capable switching system.")

pnniNodeSvccLgnGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 2, 2, 8)
)
pnniNodeSvccLgnGroup.setObjects(
      *(("PNNI-MIB", "pnniNodeSvccInitTime"),
        ("PNNI-MIB", "pnniNodeSvccRetryTime"),
        ("PNNI-MIB", "pnniNodeSvccCallingIntegrityTime"),
        ("PNNI-MIB", "pnniNodeSvccCalledIntegrityTime"),
        ("PNNI-MIB", "pnniNodeSvccTrafficDescriptorIndex"))
)
if mibBuilder.loadTexts:
    pnniNodeSvccLgnGroup.setStatus("current")
if mibBuilder.loadTexts:
    pnniNodeSvccLgnGroup.setDescription("A collection of per node SVCC-based RCC related PNNI objects required for management of a PGL/LGN capable switching system.")

pnniScopeMinGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 2, 2, 9)
)
pnniScopeMinGroup.setObjects(
      *(("PNNI-MIB", "pnniScopeLocalNetwork"),
        ("PNNI-MIB", "pnniScopeLocalNetworkPlusOne"),
        ("PNNI-MIB", "pnniScopeLocalNetworkPlusTwo"),
        ("PNNI-MIB", "pnniScopeSiteMinusOne"),
        ("PNNI-MIB", "pnniScopeIntraSite"),
        ("PNNI-MIB", "pnniScopeSitePlusOne"),
        ("PNNI-MIB", "pnniScopeOrganizationMinusOne"),
        ("PNNI-MIB", "pnniScopeIntraOrganization"),
        ("PNNI-MIB", "pnniScopeOrganizationPlusOne"),
        ("PNNI-MIB", "pnniScopeCommunityMinusOne"),
        ("PNNI-MIB", "pnniScopeIntraCommunity"),
        ("PNNI-MIB", "pnniScopeCommunityPlusOne"),
        ("PNNI-MIB", "pnniScopeRegional"),
        ("PNNI-MIB", "pnniScopeInterRegional"),
        ("PNNI-MIB", "pnniScopeGlobal"))
)
if mibBuilder.loadTexts:
    pnniScopeMinGroup.setStatus("current")
if mibBuilder.loadTexts:
    pnniScopeMinGroup.setDescription("A collection of per node scope mapping related PNNI objects required for management of a minimum function switching system.")

pnniSummaryLgnGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 2, 2, 10)
)
pnniSummaryLgnGroup.setObjects(
      *(("PNNI-MIB", "pnniSummaryType"),
        ("PNNI-MIB", "pnniSummarySuppress"),
        ("PNNI-MIB", "pnniSummaryState"),
        ("PNNI-MIB", "pnniSummaryRowStatus"))
)
if mibBuilder.loadTexts:
    pnniSummaryLgnGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    pnniSummaryLgnGroup.setDescription("A collection of PNNI objects required for controlling address summarization.")

pnniIfMinGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 2, 2, 11)
)
pnniIfMinGroup.setObjects(
      *(("PNNI-MIB", "pnniIfNodeIndex"),
        ("PNNI-MIB", "pnniIfPortId"),
        ("PNNI-MIB", "pnniIfVPCapability"),
        ("PNNI-MIB", "pnniIfAdmWeightCbr"),
        ("PNNI-MIB", "pnniIfAdmWeightRtVbr"),
        ("PNNI-MIB", "pnniIfAdmWeightNrtVbr"),
        ("PNNI-MIB", "pnniIfAdmWeightAbr"),
        ("PNNI-MIB", "pnniIfAdmWeightUbr"),
        ("PNNI-MIB", "pnniIfRccServiceCategory"),
        ("PNNI-MIB", "pnniIfRccTrafficDescrIndex"))
)
if mibBuilder.loadTexts:
    pnniIfMinGroup.setStatus("current")
if mibBuilder.loadTexts:
    pnniIfMinGroup.setDescription("A collection of per interface PNNI objects required for management of a minimum function switching system.")

pnniIfBorderGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 2, 2, 12)
)
pnniIfBorderGroup.setObjects(
    ("PNNI-MIB", "pnniIfAggrToken")
)
if mibBuilder.loadTexts:
    pnniIfBorderGroup.setStatus("current")
if mibBuilder.loadTexts:
    pnniIfBorderGroup.setDescription("A collection of per interface PNNI objects required for management of a border node.")

pnniLinkMinGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 2, 2, 13)
)
pnniLinkMinGroup.setObjects(
      *(("PNNI-MIB", "pnniLinkType"),
        ("PNNI-MIB", "pnniLinkVersion"),
        ("PNNI-MIB", "pnniLinkHelloState"),
        ("PNNI-MIB", "pnniLinkRemoteNodeId"),
        ("PNNI-MIB", "pnniLinkRemotePortId"),
        ("PNNI-MIB", "pnniLinkIfIndex"),
        ("PNNI-MIB", "pnniLinkRcvHellos"),
        ("PNNI-MIB", "pnniLinkXmtHellos"))
)
if mibBuilder.loadTexts:
    pnniLinkMinGroup.setStatus("current")
if mibBuilder.loadTexts:
    pnniLinkMinGroup.setDescription("A collection of per link PNNI objects required for management of a minimum function switching system.")

pnniLinkBorderOrLgnGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 2, 2, 14)
)
pnniLinkBorderOrLgnGroup.setObjects(
      *(("PNNI-MIB", "pnniLinkDerivedAggrToken"),
        ("PNNI-MIB", "pnniLinkUpnodeId"),
        ("PNNI-MIB", "pnniLinkUpnodeAtmAddress"),
        ("PNNI-MIB", "pnniLinkCommonPeerGroupId"))
)
if mibBuilder.loadTexts:
    pnniLinkBorderOrLgnGroup.setStatus("current")
if mibBuilder.loadTexts:
    pnniLinkBorderOrLgnGroup.setDescription("A collection of per link PNNI objects required for management of a border node or a PGL/LGN capable switching system.")

pnniLinkLgnGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 2, 2, 15)
)
pnniLinkLgnGroup.setObjects(
    ("PNNI-MIB", "pnniLinkSvccRccIndex")
)
if mibBuilder.loadTexts:
    pnniLinkLgnGroup.setStatus("current")
if mibBuilder.loadTexts:
    pnniLinkLgnGroup.setDescription("A collection of per link PNNI objects required for management of a PGL/LGN capable switching system.")

pnniNbrPeerMinGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 2, 2, 16)
)
pnniNbrPeerMinGroup.setObjects(
      *(("PNNI-MIB", "pnniNbrPeerState"),
        ("PNNI-MIB", "pnniNbrPeerPortCount"),
        ("PNNI-MIB", "pnniNbrPeerRcvDbSums"),
        ("PNNI-MIB", "pnniNbrPeerXmtDbSums"),
        ("PNNI-MIB", "pnniNbrPeerRcvPtsps"),
        ("PNNI-MIB", "pnniNbrPeerXmtPtsps"),
        ("PNNI-MIB", "pnniNbrPeerRcvPtseReqs"),
        ("PNNI-MIB", "pnniNbrPeerXmtPtseReqs"),
        ("PNNI-MIB", "pnniNbrPeerRcvPtseAcks"),
        ("PNNI-MIB", "pnniNbrPeerXmtPtseAcks"))
)
if mibBuilder.loadTexts:
    pnniNbrPeerMinGroup.setStatus("current")
if mibBuilder.loadTexts:
    pnniNbrPeerMinGroup.setDescription("A collection of per neighboring peer PNNI objects required for management of a minimum function switching system.")

pnniNbrPeerLgnGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 2, 2, 17)
)
pnniNbrPeerLgnGroup.setObjects(
    ("PNNI-MIB", "pnniNbrPeerSvccRccIndex")
)
if mibBuilder.loadTexts:
    pnniNbrPeerLgnGroup.setStatus("current")
if mibBuilder.loadTexts:
    pnniNbrPeerLgnGroup.setDescription("A collection of per neighboring peer PNNI objects required for management of a PGL/LGN capable switching system.")

pnniNbrPeerPortMinGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 2, 2, 18)
)
pnniNbrPeerPortMinGroup.setObjects(
    ("PNNI-MIB", "pnniNbrPeerPortFloodStatus")
)
if mibBuilder.loadTexts:
    pnniNbrPeerPortMinGroup.setStatus("current")
if mibBuilder.loadTexts:
    pnniNbrPeerPortMinGroup.setDescription("A collection of per port to neighboring peer PNNI objects required for management of a minimum function switching system.")

pnniSvccRccLgnGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 2, 2, 19)
)
pnniSvccRccLgnGroup.setObjects(
      *(("PNNI-MIB", "pnniSvccRccVersion"),
        ("PNNI-MIB", "pnniSvccRccHelloState"),
        ("PNNI-MIB", "pnniSvccRccRemoteNodeId"),
        ("PNNI-MIB", "pnniSvccRccRemoteAtmAddress"),
        ("PNNI-MIB", "pnniSvccRccRcvHellos"),
        ("PNNI-MIB", "pnniSvccRccXmtHellos"),
        ("PNNI-MIB", "pnniSvccRccIfIndex"),
        ("PNNI-MIB", "pnniSvccRccVpi"),
        ("PNNI-MIB", "pnniSvccRccVci"))
)
if mibBuilder.loadTexts:
    pnniSvccRccLgnGroup.setStatus("current")
if mibBuilder.loadTexts:
    pnniSvccRccLgnGroup.setDescription("A collection of per SVCC-based RCC PNNI objects required for management of a PGL/LGN capable switching system.")

pnniPtseOptionalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 2, 2, 20)
)
pnniPtseOptionalGroup.setObjects(
      *(("PNNI-MIB", "pnniPtseType"),
        ("PNNI-MIB", "pnniPtseSequenceNum"),
        ("PNNI-MIB", "pnniPtseChecksum"),
        ("PNNI-MIB", "pnniPtseLifeTime"),
        ("PNNI-MIB", "pnniPtseInfo"))
)
if mibBuilder.loadTexts:
    pnniPtseOptionalGroup.setStatus("current")
if mibBuilder.loadTexts:
    pnniPtseOptionalGroup.setDescription("A collection of optional per PTSE PNNI objects.")

pnniMapOptionalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 2, 2, 21)
)
pnniMapOptionalGroup.setObjects(
      *(("PNNI-MIB", "pnniMapType"),
        ("PNNI-MIB", "pnniMapPeerGroupId"),
        ("PNNI-MIB", "pnniMapAggrToken"),
        ("PNNI-MIB", "pnniMapRemoteNodeId"),
        ("PNNI-MIB", "pnniMapRemotePortId"),
        ("PNNI-MIB", "pnniMapVPCapability"),
        ("PNNI-MIB", "pnniMapPtseId"),
        ("PNNI-MIB", "pnniMapMetricsTag"))
)
if mibBuilder.loadTexts:
    pnniMapOptionalGroup.setStatus("current")
if mibBuilder.loadTexts:
    pnniMapOptionalGroup.setDescription("A collection of optional PNNI objects used to create a map of nodes and links in the PNNI routing domain.")

pnniMapNodeOptionalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 2, 2, 22)
)
pnniMapNodeOptionalGroup.setObjects(
      *(("PNNI-MIB", "pnniMapNodePeerGroupId"),
        ("PNNI-MIB", "pnniMapNodeAtmAddress"),
        ("PNNI-MIB", "pnniMapNodeRestrictedTransit"),
        ("PNNI-MIB", "pnniMapNodeComplexRep"),
        ("PNNI-MIB", "pnniMapNodeRestrictedBranching"),
        ("PNNI-MIB", "pnniMapNodeDatabaseOverload"),
        ("PNNI-MIB", "pnniMapNodeIAmLeader"),
        ("PNNI-MIB", "pnniMapNodeLeadershipPriority"),
        ("PNNI-MIB", "pnniMapNodePreferredPgl"),
        ("PNNI-MIB", "pnniMapNodeParentNodeId"),
        ("PNNI-MIB", "pnniMapNodeParentAtmAddress"),
        ("PNNI-MIB", "pnniMapNodeParentPeerGroupId"),
        ("PNNI-MIB", "pnniMapNodeParentPglNodeId"))
)
if mibBuilder.loadTexts:
    pnniMapNodeOptionalGroup.setStatus("current")
if mibBuilder.loadTexts:
    pnniMapNodeOptionalGroup.setDescription("A collection of optional PNNI objects used to create a map of nodes in the PNNI routing domain.")

pnniMapAddrOptionalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 2, 2, 23)
)
pnniMapAddrOptionalGroup.setObjects(
      *(("PNNI-MIB", "pnniMapAddrAddress"),
        ("PNNI-MIB", "pnniMapAddrPrefixLength"))
)
if mibBuilder.loadTexts:
    pnniMapAddrOptionalGroup.setStatus("current")
if mibBuilder.loadTexts:
    pnniMapAddrOptionalGroup.setDescription("A collection of optional PNNI objects used to create a map of reachable addresses in the PNNI routing domain.")

pnniMapTnsOptionalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 2, 2, 24)
)
pnniMapTnsOptionalGroup.setObjects(
    ("PNNI-MIB", "pnniMapTnsId")
)
if mibBuilder.loadTexts:
    pnniMapTnsOptionalGroup.setStatus("current")
if mibBuilder.loadTexts:
    pnniMapTnsOptionalGroup.setDescription("A collection of optional PNNI objects used to create a map of reachable transit networks in the PNNI routing domain.")

pnniMetricsOptionalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 2, 2, 25)
)
pnniMetricsOptionalGroup.setObjects(
      *(("PNNI-MIB", "pnniMetricsClasses"),
        ("PNNI-MIB", "pnniMetricsGcacClp"),
        ("PNNI-MIB", "pnniMetricsAdminWeight"),
        ("PNNI-MIB", "pnniMetrics1"),
        ("PNNI-MIB", "pnniMetrics2"),
        ("PNNI-MIB", "pnniMetrics3"),
        ("PNNI-MIB", "pnniMetrics4"),
        ("PNNI-MIB", "pnniMetrics5"),
        ("PNNI-MIB", "pnniMetrics6"),
        ("PNNI-MIB", "pnniMetrics7"),
        ("PNNI-MIB", "pnniMetrics8"),
        ("PNNI-MIB", "pnniMetricsRowStatus"))
)
if mibBuilder.loadTexts:
    pnniMetricsOptionalGroup.setStatus("current")
if mibBuilder.loadTexts:
    pnniMetricsOptionalGroup.setDescription("A collection of optional PNNI objects used to manage metrics and attributes associated with PNNI entities.")

pnniRouteGeneralOptionalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 2, 2, 26)
)
pnniRouteGeneralOptionalGroup.setObjects(
      *(("PNNI-MIB", "pnniRouteNodeNumber"),
        ("PNNI-MIB", "pnniRouteAddrNumber"))
)
if mibBuilder.loadTexts:
    pnniRouteGeneralOptionalGroup.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteGeneralOptionalGroup.setDescription("A collection of optional PNNI objects.")

pnniRouteNodeOptionalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 2, 2, 27)
)
pnniRouteNodeOptionalGroup.setObjects(
      *(("PNNI-MIB", "pnniRouteNodeDestPortId"),
        ("PNNI-MIB", "pnniRouteNodeProto"),
        ("PNNI-MIB", "pnniRouteNodeTimeStamp"),
        ("PNNI-MIB", "pnniRouteNodeInfo"),
        ("PNNI-MIB", "pnniRouteNodeGcacClp"),
        ("PNNI-MIB", "pnniRouteNodeFwdMetricAW"),
        ("PNNI-MIB", "pnniRouteNodeFwdMetric1"),
        ("PNNI-MIB", "pnniRouteNodeFwdMetric2"),
        ("PNNI-MIB", "pnniRouteNodeFwdMetric3"),
        ("PNNI-MIB", "pnniRouteNodeFwdMetric4"),
        ("PNNI-MIB", "pnniRouteNodeFwdMetric5"),
        ("PNNI-MIB", "pnniRouteNodeFwdMetric6"),
        ("PNNI-MIB", "pnniRouteNodeFwdMetric7"),
        ("PNNI-MIB", "pnniRouteNodeFwdMetric8"),
        ("PNNI-MIB", "pnniRouteNodeBwdMetricAW"),
        ("PNNI-MIB", "pnniRouteNodeBwdMetric1"),
        ("PNNI-MIB", "pnniRouteNodeBwdMetric2"),
        ("PNNI-MIB", "pnniRouteNodeBwdMetric3"),
        ("PNNI-MIB", "pnniRouteNodeBwdMetric4"),
        ("PNNI-MIB", "pnniRouteNodeBwdMetric5"),
        ("PNNI-MIB", "pnniRouteNodeBwdMetric6"),
        ("PNNI-MIB", "pnniRouteNodeBwdMetric7"),
        ("PNNI-MIB", "pnniRouteNodeBwdMetric8"),
        ("PNNI-MIB", "pnniRouteNodeVPCapability"),
        ("PNNI-MIB", "pnniRouteNodeStatus"))
)
if mibBuilder.loadTexts:
    pnniRouteNodeOptionalGroup.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteNodeOptionalGroup.setDescription("A collection of optional PNNI objects used to manage precalculated routes to nodes in the PNNI routing domain.")

pnniDTLOptionalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 2, 2, 28)
)
pnniDTLOptionalGroup.setObjects(
      *(("PNNI-MIB", "pnniDTLNodeId"),
        ("PNNI-MIB", "pnniDTLPortId"),
        ("PNNI-MIB", "pnniDTLLinkType"),
        ("PNNI-MIB", "pnniDTLStatus"))
)
if mibBuilder.loadTexts:
    pnniDTLOptionalGroup.setStatus("current")
if mibBuilder.loadTexts:
    pnniDTLOptionalGroup.setDescription("A collection of optional PNNI objects used to manage precalculated routes to nodes in the PNNI routing domain.")

pnniRouteAddrOptionalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 2, 2, 29)
)
pnniRouteAddrOptionalGroup.setObjects(
      *(("PNNI-MIB", "pnniRouteAddrIfIndex"),
        ("PNNI-MIB", "pnniRouteAddrAdvertisingNodeId"),
        ("PNNI-MIB", "pnniRouteAddrAdvertisedPortId"),
        ("PNNI-MIB", "pnniRouteAddrType"),
        ("PNNI-MIB", "pnniRouteAddrProto"),
        ("PNNI-MIB", "pnniRouteAddrPnniScope"),
        ("PNNI-MIB", "pnniRouteAddrVPCapability"),
        ("PNNI-MIB", "pnniRouteAddrMetricsTag"),
        ("PNNI-MIB", "pnniRouteAddrPtseId"),
        ("PNNI-MIB", "pnniRouteAddrOriginateAdvertisement"),
        ("PNNI-MIB", "pnniRouteAddrInfo"),
        ("PNNI-MIB", "pnniRouteAddrOperStatus"),
        ("PNNI-MIB", "pnniRouteAddrTimeStamp"),
        ("PNNI-MIB", "pnniRouteAddrRowStatus"))
)
if mibBuilder.loadTexts:
    pnniRouteAddrOptionalGroup.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteAddrOptionalGroup.setDescription("A collection of optional PNNI objects used to manage routes to reachable addresses in the PNNI routing domain.")

pnniRouteTnsOptionalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 2, 2, 30)
)
pnniRouteTnsOptionalGroup.setObjects(
      *(("PNNI-MIB", "pnniRouteTnsIfIndex"),
        ("PNNI-MIB", "pnniRouteTnsAdvertisingNodeId"),
        ("PNNI-MIB", "pnniRouteTnsAdvertisedPortId"),
        ("PNNI-MIB", "pnniRouteTnsRouteType"),
        ("PNNI-MIB", "pnniRouteTnsProto"),
        ("PNNI-MIB", "pnniRouteTnsPnniScope"),
        ("PNNI-MIB", "pnniRouteTnsVPCapability"),
        ("PNNI-MIB", "pnniRouteTnsMetricsTag"),
        ("PNNI-MIB", "pnniRouteTnsPtseId"),
        ("PNNI-MIB", "pnniRouteTnsOriginateAdvertisement"),
        ("PNNI-MIB", "pnniRouteTnsInfo"),
        ("PNNI-MIB", "pnniRouteTnsOperStatus"),
        ("PNNI-MIB", "pnniRouteTnsTimeStamp"),
        ("PNNI-MIB", "pnniRouteTnsRowStatus"))
)
if mibBuilder.loadTexts:
    pnniRouteTnsOptionalGroup.setStatus("current")
if mibBuilder.loadTexts:
    pnniRouteTnsOptionalGroup.setDescription("A collection of optional PNNI objects used to manage routes to reachable transit networks in the PNNI routing domain.")

pnniSummaryAddressLgnGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 2, 2, 31)
)
pnniSummaryAddressLgnGroup.setObjects(
      *(("PNNI-MIB", "pnniSummaryAddressSuppress"),
        ("PNNI-MIB", "pnniSummaryAddressState"),
        ("PNNI-MIB", "pnniSummaryAddressRowStatus"))
)
if mibBuilder.loadTexts:
    pnniSummaryAddressLgnGroup.setStatus("current")
if mibBuilder.loadTexts:
    pnniSummaryAddressLgnGroup.setDescription("A collection of PNNI objects required for controlling address summarization.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

pnniMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 353, 5, 4, 1, 2, 1, 1)
)
pnniMIBCompliance.setObjects(
      *(("PNNI-MIB", "pnniGeneralMinGroup"),
        ("PNNI-MIB", "pnniNodeMinGroup"),
        ("PNNI-MIB", "pnniNodePglMinGroup"),
        ("PNNI-MIB", "pnniNodeTimerMinGroup"),
        ("PNNI-MIB", "pnniScopeMinGroup"),
        ("PNNI-MIB", "pnniIfMinGroup"),
        ("PNNI-MIB", "pnniLinkMinGroup"),
        ("PNNI-MIB", "pnniNbrPeerMinGroup"),
        ("PNNI-MIB", "pnniNbrPeerPortMinGroup"))
)
if mibBuilder.loadTexts:
    pnniMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    pnniMIBCompliance.setDescription("The compliance statement for entities which implement the PNNI MIB. Groups of PNNI objects required for management of a minimum function node are identified by the suffix MinGroup. Groups of PNNI objects required for management of a border node are identified by the suffix BorderGroup. Groups of PNNI objects required for management of a PGL/LGN capable node are identified by the suffix LgnGroup. Groups of optional PNNI objects are identified by the suffix OptionalGroup.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "PNNI-MIB",
    **{"PnniAtmAddr": PnniAtmAddr,
       "PnniNodeIndex": PnniNodeIndex,
       "PnniNodeId": PnniNodeId,
       "PnniPortId": PnniPortId,
       "PnniAggrToken": PnniAggrToken,
       "PnniPeerGroupId": PnniPeerGroupId,
       "PnniLevel": PnniLevel,
       "PnniSvccRccIndex": PnniSvccRccIndex,
       "AtmAddrPrefix": AtmAddrPrefix,
       "PnniPrefixLength": PnniPrefixLength,
       "PnniMetricsTag": PnniMetricsTag,
       "ServiceCategory": ServiceCategory,
       "ClpType": ClpType,
       "TnsType": TnsType,
       "TnsPlan": TnsPlan,
       "PnniVersion": PnniVersion,
       "PnniHelloState": PnniHelloState,
       "atmForum": atmForum,
       "atmForumNetworkManagement": atmForumNetworkManagement,
       "atmfPnni": atmfPnni,
       "pnniMIB": pnniMIB,
       "pnniMIBObjects": pnniMIBObjects,
       "pnniBaseGroup": pnniBaseGroup,
       "pnniHighestVersion": pnniHighestVersion,
       "pnniLowestVersion": pnniLowestVersion,
       "pnniDtlCountOriginator": pnniDtlCountOriginator,
       "pnniDtlCountBorder": pnniDtlCountBorder,
       "pnniCrankbackCountOriginator": pnniCrankbackCountOriginator,
       "pnniCrankbackCountBorder": pnniCrankbackCountBorder,
       "pnniAltRouteCountOriginator": pnniAltRouteCountOriginator,
       "pnniAltRouteCountBorder": pnniAltRouteCountBorder,
       "pnniRouteFailCountOriginator": pnniRouteFailCountOriginator,
       "pnniRouteFailCountBorder": pnniRouteFailCountBorder,
       "pnniRouteFailUnreachableOriginator": pnniRouteFailUnreachableOriginator,
       "pnniRouteFailUnreachableBorder": pnniRouteFailUnreachableBorder,
       "pnniNodeTable": pnniNodeTable,
       "pnniNodeEntry": pnniNodeEntry,
       "pnniNodeIndex": pnniNodeIndex,
       "pnniNodeLevel": pnniNodeLevel,
       "pnniNodeId": pnniNodeId,
       "pnniNodeLowest": pnniNodeLowest,
       "pnniNodeAdminStatus": pnniNodeAdminStatus,
       "pnniNodeOperStatus": pnniNodeOperStatus,
       "pnniNodeDomainName": pnniNodeDomainName,
       "pnniNodeAtmAddress": pnniNodeAtmAddress,
       "pnniNodePeerGroupId": pnniNodePeerGroupId,
       "pnniNodeRestrictedTransit": pnniNodeRestrictedTransit,
       "pnniNodeComplexRep": pnniNodeComplexRep,
       "pnniNodeRestrictedBranching": pnniNodeRestrictedBranching,
       "pnniNodeDatabaseOverload": pnniNodeDatabaseOverload,
       "pnniNodePtses": pnniNodePtses,
       "pnniNodeRowStatus": pnniNodeRowStatus,
       "pnniNodePglTable": pnniNodePglTable,
       "pnniNodePglEntry": pnniNodePglEntry,
       "pnniNodePglLeadershipPriority": pnniNodePglLeadershipPriority,
       "pnniNodeCfgParentNodeIndex": pnniNodeCfgParentNodeIndex,
       "pnniNodePglInitTime": pnniNodePglInitTime,
       "pnniNodePglOverrideDelay": pnniNodePglOverrideDelay,
       "pnniNodePglReelectTime": pnniNodePglReelectTime,
       "pnniNodePglState": pnniNodePglState,
       "pnniNodePreferredPgl": pnniNodePreferredPgl,
       "pnniNodePeerGroupLeader": pnniNodePeerGroupLeader,
       "pnniNodePglTimeStamp": pnniNodePglTimeStamp,
       "pnniNodeActiveParentNodeId": pnniNodeActiveParentNodeId,
       "pnniNodeTimerTable": pnniNodeTimerTable,
       "pnniNodeTimerEntry": pnniNodeTimerEntry,
       "pnniNodePtseHolddown": pnniNodePtseHolddown,
       "pnniNodeHelloHolddown": pnniNodeHelloHolddown,
       "pnniNodeHelloInterval": pnniNodeHelloInterval,
       "pnniNodeHelloInactivityFactor": pnniNodeHelloInactivityFactor,
       "pnniNodeHlinkInact": pnniNodeHlinkInact,
       "pnniNodePtseRefreshInterval": pnniNodePtseRefreshInterval,
       "pnniNodePtseLifetimeFactor": pnniNodePtseLifetimeFactor,
       "pnniNodeRxmtInterval": pnniNodeRxmtInterval,
       "pnniNodePeerDelayedAckInterval": pnniNodePeerDelayedAckInterval,
       "pnniNodeAvcrPm": pnniNodeAvcrPm,
       "pnniNodeAvcrMt": pnniNodeAvcrMt,
       "pnniNodeCdvPm": pnniNodeCdvPm,
       "pnniNodeCtdPm": pnniNodeCtdPm,
       "pnniNodeSvccTable": pnniNodeSvccTable,
       "pnniNodeSvccEntry": pnniNodeSvccEntry,
       "pnniNodeSvccInitTime": pnniNodeSvccInitTime,
       "pnniNodeSvccRetryTime": pnniNodeSvccRetryTime,
       "pnniNodeSvccCallingIntegrityTime": pnniNodeSvccCallingIntegrityTime,
       "pnniNodeSvccCalledIntegrityTime": pnniNodeSvccCalledIntegrityTime,
       "pnniNodeSvccTrafficDescriptorIndex": pnniNodeSvccTrafficDescriptorIndex,
       "pnniScopeMappingTable": pnniScopeMappingTable,
       "pnniScopeMappingEntry": pnniScopeMappingEntry,
       "pnniScopeLocalNetwork": pnniScopeLocalNetwork,
       "pnniScopeLocalNetworkPlusOne": pnniScopeLocalNetworkPlusOne,
       "pnniScopeLocalNetworkPlusTwo": pnniScopeLocalNetworkPlusTwo,
       "pnniScopeSiteMinusOne": pnniScopeSiteMinusOne,
       "pnniScopeIntraSite": pnniScopeIntraSite,
       "pnniScopeSitePlusOne": pnniScopeSitePlusOne,
       "pnniScopeOrganizationMinusOne": pnniScopeOrganizationMinusOne,
       "pnniScopeIntraOrganization": pnniScopeIntraOrganization,
       "pnniScopeOrganizationPlusOne": pnniScopeOrganizationPlusOne,
       "pnniScopeCommunityMinusOne": pnniScopeCommunityMinusOne,
       "pnniScopeIntraCommunity": pnniScopeIntraCommunity,
       "pnniScopeCommunityPlusOne": pnniScopeCommunityPlusOne,
       "pnniScopeRegional": pnniScopeRegional,
       "pnniScopeInterRegional": pnniScopeInterRegional,
       "pnniScopeGlobal": pnniScopeGlobal,
       "pnniSummaryTable": pnniSummaryTable,
       "pnniSummaryEntry": pnniSummaryEntry,
       "pnniSummaryAddress": pnniSummaryAddress,
       "pnniSummaryPrefixLength": pnniSummaryPrefixLength,
       "pnniSummaryType": pnniSummaryType,
       "pnniSummarySuppress": pnniSummarySuppress,
       "pnniSummaryState": pnniSummaryState,
       "pnniSummaryRowStatus": pnniSummaryRowStatus,
       "pnniIfTable": pnniIfTable,
       "pnniIfEntry": pnniIfEntry,
       "pnniIfNodeIndex": pnniIfNodeIndex,
       "pnniIfPortId": pnniIfPortId,
       "pnniIfAggrToken": pnniIfAggrToken,
       "pnniIfVPCapability": pnniIfVPCapability,
       "pnniIfAdmWeightCbr": pnniIfAdmWeightCbr,
       "pnniIfAdmWeightRtVbr": pnniIfAdmWeightRtVbr,
       "pnniIfAdmWeightNrtVbr": pnniIfAdmWeightNrtVbr,
       "pnniIfAdmWeightAbr": pnniIfAdmWeightAbr,
       "pnniIfAdmWeightUbr": pnniIfAdmWeightUbr,
       "pnniIfRccServiceCategory": pnniIfRccServiceCategory,
       "pnniIfRccTrafficDescrIndex": pnniIfRccTrafficDescrIndex,
       "pnniLinkTable": pnniLinkTable,
       "pnniLinkEntry": pnniLinkEntry,
       "pnniLinkPortId": pnniLinkPortId,
       "pnniLinkType": pnniLinkType,
       "pnniLinkVersion": pnniLinkVersion,
       "pnniLinkHelloState": pnniLinkHelloState,
       "pnniLinkRemoteNodeId": pnniLinkRemoteNodeId,
       "pnniLinkRemotePortId": pnniLinkRemotePortId,
       "pnniLinkDerivedAggrToken": pnniLinkDerivedAggrToken,
       "pnniLinkUpnodeId": pnniLinkUpnodeId,
       "pnniLinkUpnodeAtmAddress": pnniLinkUpnodeAtmAddress,
       "pnniLinkCommonPeerGroupId": pnniLinkCommonPeerGroupId,
       "pnniLinkIfIndex": pnniLinkIfIndex,
       "pnniLinkSvccRccIndex": pnniLinkSvccRccIndex,
       "pnniLinkRcvHellos": pnniLinkRcvHellos,
       "pnniLinkXmtHellos": pnniLinkXmtHellos,
       "pnniNbrPeerTable": pnniNbrPeerTable,
       "pnniNbrPeerEntry": pnniNbrPeerEntry,
       "pnniNbrPeerRemoteNodeId": pnniNbrPeerRemoteNodeId,
       "pnniNbrPeerState": pnniNbrPeerState,
       "pnniNbrPeerSvccRccIndex": pnniNbrPeerSvccRccIndex,
       "pnniNbrPeerPortCount": pnniNbrPeerPortCount,
       "pnniNbrPeerRcvDbSums": pnniNbrPeerRcvDbSums,
       "pnniNbrPeerXmtDbSums": pnniNbrPeerXmtDbSums,
       "pnniNbrPeerRcvPtsps": pnniNbrPeerRcvPtsps,
       "pnniNbrPeerXmtPtsps": pnniNbrPeerXmtPtsps,
       "pnniNbrPeerRcvPtseReqs": pnniNbrPeerRcvPtseReqs,
       "pnniNbrPeerXmtPtseReqs": pnniNbrPeerXmtPtseReqs,
       "pnniNbrPeerRcvPtseAcks": pnniNbrPeerRcvPtseAcks,
       "pnniNbrPeerXmtPtseAcks": pnniNbrPeerXmtPtseAcks,
       "pnniNbrPeerPortTable": pnniNbrPeerPortTable,
       "pnniNbrPeerPortEntry": pnniNbrPeerPortEntry,
       "pnniNbrPeerPortId": pnniNbrPeerPortId,
       "pnniNbrPeerPortFloodStatus": pnniNbrPeerPortFloodStatus,
       "pnniSvccRccTable": pnniSvccRccTable,
       "pnniSvccRccEntry": pnniSvccRccEntry,
       "pnniSvccRccIndex": pnniSvccRccIndex,
       "pnniSvccRccVersion": pnniSvccRccVersion,
       "pnniSvccRccHelloState": pnniSvccRccHelloState,
       "pnniSvccRccRemoteNodeId": pnniSvccRccRemoteNodeId,
       "pnniSvccRccRemoteAtmAddress": pnniSvccRccRemoteAtmAddress,
       "pnniSvccRccRcvHellos": pnniSvccRccRcvHellos,
       "pnniSvccRccXmtHellos": pnniSvccRccXmtHellos,
       "pnniSvccRccIfIndex": pnniSvccRccIfIndex,
       "pnniSvccRccVpi": pnniSvccRccVpi,
       "pnniSvccRccVci": pnniSvccRccVci,
       "pnniPtseTable": pnniPtseTable,
       "pnniPtseEntry": pnniPtseEntry,
       "pnniPtseOriginatingNodeId": pnniPtseOriginatingNodeId,
       "pnniPtseId": pnniPtseId,
       "pnniPtseType": pnniPtseType,
       "pnniPtseSequenceNum": pnniPtseSequenceNum,
       "pnniPtseChecksum": pnniPtseChecksum,
       "pnniPtseLifeTime": pnniPtseLifeTime,
       "pnniPtseInfo": pnniPtseInfo,
       "pnniMapTable": pnniMapTable,
       "pnniMapEntry": pnniMapEntry,
       "pnniMapOriginatingNodeId": pnniMapOriginatingNodeId,
       "pnniMapOriginatingPortId": pnniMapOriginatingPortId,
       "pnniMapIndex": pnniMapIndex,
       "pnniMapType": pnniMapType,
       "pnniMapPeerGroupId": pnniMapPeerGroupId,
       "pnniMapAggrToken": pnniMapAggrToken,
       "pnniMapRemoteNodeId": pnniMapRemoteNodeId,
       "pnniMapRemotePortId": pnniMapRemotePortId,
       "pnniMapVPCapability": pnniMapVPCapability,
       "pnniMapPtseId": pnniMapPtseId,
       "pnniMapMetricsTag": pnniMapMetricsTag,
       "pnniMapNodeTable": pnniMapNodeTable,
       "pnniMapNodeEntry": pnniMapNodeEntry,
       "pnniMapNodeId": pnniMapNodeId,
       "pnniMapNodePeerGroupId": pnniMapNodePeerGroupId,
       "pnniMapNodeAtmAddress": pnniMapNodeAtmAddress,
       "pnniMapNodeRestrictedTransit": pnniMapNodeRestrictedTransit,
       "pnniMapNodeComplexRep": pnniMapNodeComplexRep,
       "pnniMapNodeRestrictedBranching": pnniMapNodeRestrictedBranching,
       "pnniMapNodeDatabaseOverload": pnniMapNodeDatabaseOverload,
       "pnniMapNodeIAmLeader": pnniMapNodeIAmLeader,
       "pnniMapNodeLeadershipPriority": pnniMapNodeLeadershipPriority,
       "pnniMapNodePreferredPgl": pnniMapNodePreferredPgl,
       "pnniMapNodeParentNodeId": pnniMapNodeParentNodeId,
       "pnniMapNodeParentAtmAddress": pnniMapNodeParentAtmAddress,
       "pnniMapNodeParentPeerGroupId": pnniMapNodeParentPeerGroupId,
       "pnniMapNodeParentPglNodeId": pnniMapNodeParentPglNodeId,
       "pnniMapAddrTable": pnniMapAddrTable,
       "pnniMapAddrEntry": pnniMapAddrEntry,
       "pnniMapAddrAdvertisingNodeId": pnniMapAddrAdvertisingNodeId,
       "pnniMapAddrAdvertisedPortId": pnniMapAddrAdvertisedPortId,
       "pnniMapAddrIndex": pnniMapAddrIndex,
       "pnniMapAddrAddress": pnniMapAddrAddress,
       "pnniMapAddrPrefixLength": pnniMapAddrPrefixLength,
       "pnniMapTnsTable": pnniMapTnsTable,
       "pnniMapTnsEntry": pnniMapTnsEntry,
       "pnniMapTnsAdvertisingNodeId": pnniMapTnsAdvertisingNodeId,
       "pnniMapTnsAdvertisedPortId": pnniMapTnsAdvertisedPortId,
       "pnniMapTnsType": pnniMapTnsType,
       "pnniMapTnsPlan": pnniMapTnsPlan,
       "pnniMapTnsId": pnniMapTnsId,
       "pnniMetricsTable": pnniMetricsTable,
       "pnniMetricsEntry": pnniMetricsEntry,
       "pnniMetricsTag": pnniMetricsTag,
       "pnniMetricsDirection": pnniMetricsDirection,
       "pnniMetricsIndex": pnniMetricsIndex,
       "pnniMetricsClasses": pnniMetricsClasses,
       "pnniMetricsGcacClp": pnniMetricsGcacClp,
       "pnniMetricsAdminWeight": pnniMetricsAdminWeight,
       "pnniMetrics1": pnniMetrics1,
       "pnniMetrics2": pnniMetrics2,
       "pnniMetrics3": pnniMetrics3,
       "pnniMetrics4": pnniMetrics4,
       "pnniMetrics5": pnniMetrics5,
       "pnniMetrics6": pnniMetrics6,
       "pnniMetrics7": pnniMetrics7,
       "pnniMetrics8": pnniMetrics8,
       "pnniMetricsRowStatus": pnniMetricsRowStatus,
       "pnniRoutingGroup": pnniRoutingGroup,
       "pnniRouteBaseGroup": pnniRouteBaseGroup,
       "pnniRouteNodeNumber": pnniRouteNodeNumber,
       "pnniRouteAddrNumber": pnniRouteAddrNumber,
       "pnniRouteNodeTable": pnniRouteNodeTable,
       "pnniRouteNodeEntry": pnniRouteNodeEntry,
       "pnniRouteNodeClass": pnniRouteNodeClass,
       "pnniRouteNodeDestNodeId": pnniRouteNodeDestNodeId,
       "pnniRouteNodeDTL": pnniRouteNodeDTL,
       "pnniRouteNodeDestPortId": pnniRouteNodeDestPortId,
       "pnniRouteNodeProto": pnniRouteNodeProto,
       "pnniRouteNodeTimeStamp": pnniRouteNodeTimeStamp,
       "pnniRouteNodeInfo": pnniRouteNodeInfo,
       "pnniRouteNodeGcacClp": pnniRouteNodeGcacClp,
       "pnniRouteNodeFwdMetricAW": pnniRouteNodeFwdMetricAW,
       "pnniRouteNodeFwdMetric1": pnniRouteNodeFwdMetric1,
       "pnniRouteNodeFwdMetric2": pnniRouteNodeFwdMetric2,
       "pnniRouteNodeFwdMetric3": pnniRouteNodeFwdMetric3,
       "pnniRouteNodeFwdMetric4": pnniRouteNodeFwdMetric4,
       "pnniRouteNodeFwdMetric5": pnniRouteNodeFwdMetric5,
       "pnniRouteNodeFwdMetric6": pnniRouteNodeFwdMetric6,
       "pnniRouteNodeFwdMetric7": pnniRouteNodeFwdMetric7,
       "pnniRouteNodeFwdMetric8": pnniRouteNodeFwdMetric8,
       "pnniRouteNodeBwdMetricAW": pnniRouteNodeBwdMetricAW,
       "pnniRouteNodeBwdMetric1": pnniRouteNodeBwdMetric1,
       "pnniRouteNodeBwdMetric2": pnniRouteNodeBwdMetric2,
       "pnniRouteNodeBwdMetric3": pnniRouteNodeBwdMetric3,
       "pnniRouteNodeBwdMetric4": pnniRouteNodeBwdMetric4,
       "pnniRouteNodeBwdMetric5": pnniRouteNodeBwdMetric5,
       "pnniRouteNodeBwdMetric6": pnniRouteNodeBwdMetric6,
       "pnniRouteNodeBwdMetric7": pnniRouteNodeBwdMetric7,
       "pnniRouteNodeBwdMetric8": pnniRouteNodeBwdMetric8,
       "pnniRouteNodeVPCapability": pnniRouteNodeVPCapability,
       "pnniRouteNodeStatus": pnniRouteNodeStatus,
       "pnniDTLTable": pnniDTLTable,
       "pnniDTLEntry": pnniDTLEntry,
       "pnniDTLIndex": pnniDTLIndex,
       "pnniDTLEntryIndex": pnniDTLEntryIndex,
       "pnniDTLNodeId": pnniDTLNodeId,
       "pnniDTLPortId": pnniDTLPortId,
       "pnniDTLLinkType": pnniDTLLinkType,
       "pnniDTLStatus": pnniDTLStatus,
       "pnniRouteAddrTable": pnniRouteAddrTable,
       "pnniRouteAddrEntry": pnniRouteAddrEntry,
       "pnniRouteAddrAddress": pnniRouteAddrAddress,
       "pnniRouteAddrPrefixLength": pnniRouteAddrPrefixLength,
       "pnniRouteAddrIndex": pnniRouteAddrIndex,
       "pnniRouteAddrIfIndex": pnniRouteAddrIfIndex,
       "pnniRouteAddrAdvertisingNodeId": pnniRouteAddrAdvertisingNodeId,
       "pnniRouteAddrAdvertisedPortId": pnniRouteAddrAdvertisedPortId,
       "pnniRouteAddrType": pnniRouteAddrType,
       "pnniRouteAddrProto": pnniRouteAddrProto,
       "pnniRouteAddrPnniScope": pnniRouteAddrPnniScope,
       "pnniRouteAddrVPCapability": pnniRouteAddrVPCapability,
       "pnniRouteAddrMetricsTag": pnniRouteAddrMetricsTag,
       "pnniRouteAddrPtseId": pnniRouteAddrPtseId,
       "pnniRouteAddrOriginateAdvertisement": pnniRouteAddrOriginateAdvertisement,
       "pnniRouteAddrInfo": pnniRouteAddrInfo,
       "pnniRouteAddrOperStatus": pnniRouteAddrOperStatus,
       "pnniRouteAddrTimeStamp": pnniRouteAddrTimeStamp,
       "pnniRouteAddrRowStatus": pnniRouteAddrRowStatus,
       "pnniRouteTnsTable": pnniRouteTnsTable,
       "pnniRouteTnsEntry": pnniRouteTnsEntry,
       "pnniRouteTnsType": pnniRouteTnsType,
       "pnniRouteTnsPlan": pnniRouteTnsPlan,
       "pnniRouteTnsId": pnniRouteTnsId,
       "pnniRouteTnsIndex": pnniRouteTnsIndex,
       "pnniRouteTnsIfIndex": pnniRouteTnsIfIndex,
       "pnniRouteTnsAdvertisingNodeId": pnniRouteTnsAdvertisingNodeId,
       "pnniRouteTnsAdvertisedPortId": pnniRouteTnsAdvertisedPortId,
       "pnniRouteTnsRouteType": pnniRouteTnsRouteType,
       "pnniRouteTnsProto": pnniRouteTnsProto,
       "pnniRouteTnsPnniScope": pnniRouteTnsPnniScope,
       "pnniRouteTnsVPCapability": pnniRouteTnsVPCapability,
       "pnniRouteTnsMetricsTag": pnniRouteTnsMetricsTag,
       "pnniRouteTnsPtseId": pnniRouteTnsPtseId,
       "pnniRouteTnsOriginateAdvertisement": pnniRouteTnsOriginateAdvertisement,
       "pnniRouteTnsInfo": pnniRouteTnsInfo,
       "pnniRouteTnsOperStatus": pnniRouteTnsOperStatus,
       "pnniRouteTnsTimeStamp": pnniRouteTnsTimeStamp,
       "pnniRouteTnsRowStatus": pnniRouteTnsRowStatus,
       "pnniSummaryAddressTable": pnniSummaryAddressTable,
       "pnniSummaryAddressEntry": pnniSummaryAddressEntry,
       "pnniSummaryAddressType": pnniSummaryAddressType,
       "pnniSummaryAddressAddress": pnniSummaryAddressAddress,
       "pnniSummaryAddressPrefixLength": pnniSummaryAddressPrefixLength,
       "pnniSummaryAddressSuppress": pnniSummaryAddressSuppress,
       "pnniSummaryAddressState": pnniSummaryAddressState,
       "pnniSummaryAddressRowStatus": pnniSummaryAddressRowStatus,
       "pnniMIBConformance": pnniMIBConformance,
       "pnniMIBCompliances": pnniMIBCompliances,
       "pnniMIBCompliance": pnniMIBCompliance,
       "pnniMIBGroups": pnniMIBGroups,
       "pnniGeneralMinGroup": pnniGeneralMinGroup,
       "pnniGeneralBorderGroup": pnniGeneralBorderGroup,
       "pnniNodeMinGroup": pnniNodeMinGroup,
       "pnniNodePglMinGroup": pnniNodePglMinGroup,
       "pnniNodePglLgnGroup": pnniNodePglLgnGroup,
       "pnniNodeTimerMinGroup": pnniNodeTimerMinGroup,
       "pnniNodeTimerLgnGroup": pnniNodeTimerLgnGroup,
       "pnniNodeSvccLgnGroup": pnniNodeSvccLgnGroup,
       "pnniScopeMinGroup": pnniScopeMinGroup,
       "pnniSummaryLgnGroup": pnniSummaryLgnGroup,
       "pnniIfMinGroup": pnniIfMinGroup,
       "pnniIfBorderGroup": pnniIfBorderGroup,
       "pnniLinkMinGroup": pnniLinkMinGroup,
       "pnniLinkBorderOrLgnGroup": pnniLinkBorderOrLgnGroup,
       "pnniLinkLgnGroup": pnniLinkLgnGroup,
       "pnniNbrPeerMinGroup": pnniNbrPeerMinGroup,
       "pnniNbrPeerLgnGroup": pnniNbrPeerLgnGroup,
       "pnniNbrPeerPortMinGroup": pnniNbrPeerPortMinGroup,
       "pnniSvccRccLgnGroup": pnniSvccRccLgnGroup,
       "pnniPtseOptionalGroup": pnniPtseOptionalGroup,
       "pnniMapOptionalGroup": pnniMapOptionalGroup,
       "pnniMapNodeOptionalGroup": pnniMapNodeOptionalGroup,
       "pnniMapAddrOptionalGroup": pnniMapAddrOptionalGroup,
       "pnniMapTnsOptionalGroup": pnniMapTnsOptionalGroup,
       "pnniMetricsOptionalGroup": pnniMetricsOptionalGroup,
       "pnniRouteGeneralOptionalGroup": pnniRouteGeneralOptionalGroup,
       "pnniRouteNodeOptionalGroup": pnniRouteNodeOptionalGroup,
       "pnniDTLOptionalGroup": pnniDTLOptionalGroup,
       "pnniRouteAddrOptionalGroup": pnniRouteAddrOptionalGroup,
       "pnniRouteTnsOptionalGroup": pnniRouteTnsOptionalGroup,
       "pnniSummaryAddressLgnGroup": pnniSummaryAddressLgnGroup}
)
