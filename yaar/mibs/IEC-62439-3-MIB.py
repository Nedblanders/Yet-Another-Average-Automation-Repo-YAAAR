# SNMP MIB module (IEC-62439-3-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\IEC-62439-3-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:30:50 2026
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
 MacAddress,
 PhysAddress,
 RowStatus,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

iec62439 = ModuleIdentity(
    (1, 0, 62439)
)
if mibBuilder.loadTexts:
    iec62439.setRevisions(
        ("2014-05-22 00:00",
         "2012-02-17 00:00",
         "2011-08-26 00:00",
         "2008-11-10 00:00",
         "2006-12-16 00:00")
    )
if mibBuilder.loadTexts:
    iec62439.setLastUpdated("201405220000Z")
if mibBuilder.loadTexts:
    iec62439.setOrganization("IEC/SC 65C")
if mibBuilder.loadTexts:
    iec62439.setContactInfo("International Electrotechnical Commission IEC Central Office 3, rue de Varembe P.O. Box 131 1211 GENEVA 20 Switzerland Phone: +41 22 919 02 11 Fax: +41 22 919 03 00 email: info@iec.ch")
if mibBuilder.loadTexts:
    iec62439.setDescription("This MIB module defines the Network Management interfaces for the redundancy protocols defined by the IEC 62439 suite. This MIB exposes the IEC62439-3 objects (PRP + HSR)")


# Types definitions


# TEXTUAL-CONVENTIONS



class SecondFraction(TextualConvention, Integer32):
    status = "current"
    displayHint = "d"
    if mibBuilder.loadTexts:
        description = "time interval expressed in multiple of 2**-16 = 15,7 microseconds this corresponds to the fraction of seconds in the NTP time representation the minimum time is 0 microseconds, the maximum 18 hours"
    if mibBuilder.loadTexts:
        reference = "IEC 62439-3"


# MIB Managed Objects in the order of their OIDs

_Mrp_ObjectIdentity = ObjectIdentity
mrp = _Mrp_ObjectIdentity(
    (1, 0, 62439, 1)
)
_Prp_ObjectIdentity = ObjectIdentity
prp = _Prp_ObjectIdentity(
    (1, 0, 62439, 2)
)
_LinkRedundancyEntityNotifications_ObjectIdentity = ObjectIdentity
linkRedundancyEntityNotifications = _LinkRedundancyEntityNotifications_ObjectIdentity(
    (1, 0, 62439, 2, 20)
)
_LinkRedundancyEntityObjects_ObjectIdentity = ObjectIdentity
linkRedundancyEntityObjects = _LinkRedundancyEntityObjects_ObjectIdentity(
    (1, 0, 62439, 2, 21)
)
_LreConfiguration_ObjectIdentity = ObjectIdentity
lreConfiguration = _LreConfiguration_ObjectIdentity(
    (1, 0, 62439, 2, 21, 0)
)
_LreConfigurationGeneralGroup_ObjectIdentity = ObjectIdentity
lreConfigurationGeneralGroup = _LreConfigurationGeneralGroup_ObjectIdentity(
    (1, 0, 62439, 2, 21, 0, 0)
)
_LreManufacturerName_Type = DisplayString
_LreManufacturerName_Object = MibScalar
lreManufacturerName = _LreManufacturerName_Object(
    (1, 0, 62439, 2, 21, 0, 0, 1),
    _LreManufacturerName_Type()
)
lreManufacturerName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lreManufacturerName.setStatus("current")
if mibBuilder.loadTexts:
    lreManufacturerName.setDescription("specifies the name of the LRE device manufacturer")
_LreInterfaceCount_Type = Integer32
_LreInterfaceCount_Object = MibScalar
lreInterfaceCount = _LreInterfaceCount_Object(
    (1, 0, 62439, 2, 21, 0, 0, 2),
    _LreInterfaceCount_Type()
)
lreInterfaceCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lreInterfaceCount.setStatus("current")
if mibBuilder.loadTexts:
    lreInterfaceCount.setDescription("total number of LREs present in this system.")
_LreConfigurationInterfaceGroup_ObjectIdentity = ObjectIdentity
lreConfigurationInterfaceGroup = _LreConfigurationInterfaceGroup_ObjectIdentity(
    (1, 0, 62439, 2, 21, 0, 1)
)
_LreConfigurationInterfaces_ObjectIdentity = ObjectIdentity
lreConfigurationInterfaces = _LreConfigurationInterfaces_ObjectIdentity(
    (1, 0, 62439, 2, 21, 0, 1, 0)
)
_LreInterfaceConfigTable_Object = MibTable
lreInterfaceConfigTable = _LreInterfaceConfigTable_Object(
    (1, 0, 62439, 2, 21, 0, 1, 0, 1)
)
if mibBuilder.loadTexts:
    lreInterfaceConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    lreInterfaceConfigTable.setDescription("list of PRP/HSR LREs. Each entry corresponds to one PRP/HSR Link Redundancy Entity (LRE), each representing a pair of LAN ports A and B. Basic devices supporting PRP/HSR may have only one LRE and thus one entry in the table, while more complex devices may have several entries for multiple LREs.")
_LreInterfaceConfigEntry_Object = MibTableRow
lreInterfaceConfigEntry = _LreInterfaceConfigEntry_Object(
    (1, 0, 62439, 2, 21, 0, 1, 0, 1, 1)
)
lreInterfaceConfigEntry.setIndexNames(
    (0, "IEC-62439-3-MIB", "lreInterfaceConfigIndex"),
)
if mibBuilder.loadTexts:
    lreInterfaceConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    lreInterfaceConfigEntry.setDescription("each entry contains management information applicable to a particular LRE.")
_LreInterfaceConfigIndex_Type = Unsigned32
_LreInterfaceConfigIndex_Object = MibTableColumn
lreInterfaceConfigIndex = _LreInterfaceConfigIndex_Object(
    (1, 0, 62439, 2, 21, 0, 1, 0, 1, 1, 1),
    _LreInterfaceConfigIndex_Type()
)
lreInterfaceConfigIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    lreInterfaceConfigIndex.setStatus("current")
if mibBuilder.loadTexts:
    lreInterfaceConfigIndex.setDescription("A unique value for each LRE.")
_LreRowStatus_Type = RowStatus
_LreRowStatus_Object = MibTableColumn
lreRowStatus = _LreRowStatus_Object(
    (1, 0, 62439, 2, 21, 0, 1, 0, 1, 1, 2),
    _LreRowStatus_Type()
)
lreRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    lreRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    lreRowStatus.setDescription("indicates the status of the LRE table entry")


class _LreNodeType_Type(Integer32):
    """Custom type lreNodeType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("prpmode1", 1),
          ("hsr", 2))
    )


_LreNodeType_Type.__name__ = "Integer32"
_LreNodeType_Object = MibTableColumn
lreNodeType = _LreNodeType_Object(
    (1, 0, 62439, 2, 21, 0, 1, 0, 1, 1, 3),
    _LreNodeType_Type()
)
lreNodeType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    lreNodeType.setStatus("current")
if mibBuilder.loadTexts:
    lreNodeType.setDescription("specifies the operation mode of the LRE:PRP mode 1(1), HSR mode(2) Note: PRP mode 0 is considered deprecated and is not supported by this revision of the MIB")
_LreNodeName_Type = DisplayString
_LreNodeName_Object = MibTableColumn
lreNodeName = _LreNodeName_Object(
    (1, 0, 62439, 2, 21, 0, 1, 0, 1, 1, 4),
    _LreNodeName_Type()
)
lreNodeName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    lreNodeName.setStatus("current")
if mibBuilder.loadTexts:
    lreNodeName.setDescription("specifies this LRE's node name")


class _LreVersionName_Type(OctetString):
    """Custom type lreVersionName based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_LreVersionName_Type.__name__ = "OctetString"
_LreVersionName_Object = MibTableColumn
lreVersionName = _LreVersionName_Object(
    (1, 0, 62439, 2, 21, 0, 1, 0, 1, 1, 5),
    _LreVersionName_Type()
)
lreVersionName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lreVersionName.setStatus("current")
if mibBuilder.loadTexts:
    lreVersionName.setDescription("specifies the version of this LRE's software")
_LreMacAddress_Type = MacAddress
_LreMacAddress_Object = MibTableColumn
lreMacAddress = _LreMacAddress_Object(
    (1, 0, 62439, 2, 21, 0, 1, 0, 1, 1, 6),
    _LreMacAddress_Type()
)
lreMacAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    lreMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    lreMacAddress.setDescription("Specified the MAC address to be used by this LRE, MAC addresses are identical for all ports of a single LRE")


class _LrePortAdminStateA_Type(Integer32):
    """Custom type lrePortAdminStateA based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("notActive", 1),
          ("active", 2))
    )


_LrePortAdminStateA_Type.__name__ = "Integer32"
_LrePortAdminStateA_Object = MibTableColumn
lrePortAdminStateA = _LrePortAdminStateA_Object(
    (1, 0, 62439, 2, 21, 0, 1, 0, 1, 1, 7),
    _LrePortAdminStateA_Type()
)
lrePortAdminStateA.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    lrePortAdminStateA.setStatus("current")
if mibBuilder.loadTexts:
    lrePortAdminStateA.setDescription("Specifies whether the port A shall be active or not Active through administrative action (Default: active).")


class _LrePortAdminStateB_Type(Integer32):
    """Custom type lrePortAdminStateB based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("notActive", 1),
          ("active", 2))
    )


_LrePortAdminStateB_Type.__name__ = "Integer32"
_LrePortAdminStateB_Object = MibTableColumn
lrePortAdminStateB = _LrePortAdminStateB_Object(
    (1, 0, 62439, 2, 21, 0, 1, 0, 1, 1, 8),
    _LrePortAdminStateB_Type()
)
lrePortAdminStateB.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    lrePortAdminStateB.setStatus("current")
if mibBuilder.loadTexts:
    lrePortAdminStateB.setDescription("Specifies whether the port B shall be active or not Active through administrative action (Default: active).")


class _LreLinkStatusA_Type(Integer32):
    """Custom type lreLinkStatusA based on Integer32"""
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


_LreLinkStatusA_Type.__name__ = "Integer32"
_LreLinkStatusA_Object = MibTableColumn
lreLinkStatusA = _LreLinkStatusA_Object(
    (1, 0, 62439, 2, 21, 0, 1, 0, 1, 1, 9),
    _LreLinkStatusA_Type()
)
lreLinkStatusA.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lreLinkStatusA.setStatus("current")
if mibBuilder.loadTexts:
    lreLinkStatusA.setDescription("shows the actual link status of the LRE's port A")


class _LreLinkStatusB_Type(Integer32):
    """Custom type lreLinkStatusB based on Integer32"""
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


_LreLinkStatusB_Type.__name__ = "Integer32"
_LreLinkStatusB_Object = MibTableColumn
lreLinkStatusB = _LreLinkStatusB_Object(
    (1, 0, 62439, 2, 21, 0, 1, 0, 1, 1, 10),
    _LreLinkStatusB_Type()
)
lreLinkStatusB.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lreLinkStatusB.setStatus("current")
if mibBuilder.loadTexts:
    lreLinkStatusB.setDescription("shows the actual link status of the LRE's port B")


class _LreDuplicateDiscard_Type(Integer32):
    """Custom type lreDuplicateDiscard based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("doNotDiscard", 1),
          ("discard", 2))
    )


_LreDuplicateDiscard_Type.__name__ = "Integer32"
_LreDuplicateDiscard_Object = MibTableColumn
lreDuplicateDiscard = _LreDuplicateDiscard_Object(
    (1, 0, 62439, 2, 21, 0, 1, 0, 1, 1, 11),
    _LreDuplicateDiscard_Type()
)
lreDuplicateDiscard.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    lreDuplicateDiscard.setStatus("current")
if mibBuilder.loadTexts:
    lreDuplicateDiscard.setDescription("specifies whether a duplicate discard algorithm is used at reception (Default: discard).")


class _LreTransparentReception_Type(Integer32):
    """Custom type lreTransparentReception based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("removeRCT", 1),
          ("passRCT", 2))
    )


_LreTransparentReception_Type.__name__ = "Integer32"
_LreTransparentReception_Object = MibTableColumn
lreTransparentReception = _LreTransparentReception_Object(
    (1, 0, 62439, 2, 21, 0, 1, 0, 1, 1, 12),
    _LreTransparentReception_Type()
)
lreTransparentReception.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    lreTransparentReception.setStatus("current")
if mibBuilder.loadTexts:
    lreTransparentReception.setDescription("if removeRCT is configured, the RCT is removed when forwarding to the upper layers, only applicable for PRP LRE (Default: removeRCT).")


class _LreHsrLREMode_Type(Integer32):
    """Custom type lreHsrLREMode based on Integer32"""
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
        *(("modeh", 1),
          ("moden", 2),
          ("modet", 3),
          ("modeu", 4),
          ("modem", 5))
    )


_LreHsrLREMode_Type.__name__ = "Integer32"
_LreHsrLREMode_Object = MibTableColumn
lreHsrLREMode = _LreHsrLREMode_Object(
    (1, 0, 62439, 2, 21, 0, 1, 0, 1, 1, 13),
    _LreHsrLREMode_Type()
)
lreHsrLREMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    lreHsrLREMode.setStatus("current")
if mibBuilder.loadTexts:
    lreHsrLREMode.setDescription("This enumeration is only applicable if the LRE is an HSR bridging node or RedBox. It shows the mode of the HSR LRE: (1) Default mode: The HSR LRE is in mode h and bridges tagged HSR traffic (2) Optional mode: The HSR LRE is in mode n and bridging between its HSR ports Is disabled. Traffic is HSR tagged. (3) Optional mode: The HSR LRE is in mode t and bridges non-tagged HSR traffic between its HSR ports (4) Optional mode: The HSR LRE is in mode u and behaves like in mode h, except it does not remove unicast messages (5) Optional mode: The HSR LRE is configured in mixed mode. HSR frames are handled according to mode h. Non-HSR frames are handled according to 802.1D bridging rules.")


class _LreSwitchingEndNode_Type(Integer32):
    """Custom type lreSwitchingEndNode based on Integer32"""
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
        *(("nonbridgingnode", 1),
          ("bridgingunspecified", 2),
          ("prpnode", 3),
          ("hsrredboxsan", 4),
          ("hsrnode", 5),
          ("hsrredboxhsr", 6),
          ("hsrredboxprpa", 7),
          ("hsrredboxprpb", 8))
    )


_LreSwitchingEndNode_Type.__name__ = "Integer32"
_LreSwitchingEndNode_Object = MibTableColumn
lreSwitchingEndNode = _LreSwitchingEndNode_Object(
    (1, 0, 62439, 2, 21, 0, 1, 0, 1, 1, 14),
    _LreSwitchingEndNode_Type()
)
lreSwitchingEndNode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    lreSwitchingEndNode.setStatus("current")
if mibBuilder.loadTexts:
    lreSwitchingEndNode.setDescription("This enumeration shows which feature is enabled in this particular LRE: (1): an unspecified non-bridging node, e.g. SRP. (2): an unspecified bridging node, e.g. RSTP. (3): a PRP node/RedBox. (4): an HSR RedBox with regular Ethernet traffic on its interlink. (5): an HSR switching node. (6): an HSR RedBox with HSR tagged traffic on its interlink. (7): an HSR RedBox with PRP traffic for LAN A on its interlink. (8): an HSR RedBox with PRP traffic for LAN B on its interlink.")


class _LreRedBoxIdentity_Type(Integer32):
    """Custom type lreRedBoxIdentity based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(2,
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
              15)
        )
    )
    namedValues = NamedValues(
        *(("id1a", 2),
          ("id1b", 3),
          ("id2a", 4),
          ("id2b", 5),
          ("id3a", 6),
          ("id3b", 7),
          ("id4a", 8),
          ("id4b", 9),
          ("id5a", 10),
          ("id5b", 11),
          ("id6a", 12),
          ("id6b", 13),
          ("id7a", 14),
          ("id7b", 15))
    )


_LreRedBoxIdentity_Type.__name__ = "Integer32"
_LreRedBoxIdentity_Object = MibTableColumn
lreRedBoxIdentity = _LreRedBoxIdentity_Object(
    (1, 0, 62439, 2, 21, 0, 1, 0, 1, 1, 15),
    _LreRedBoxIdentity_Type()
)
lreRedBoxIdentity.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    lreRedBoxIdentity.setStatus("current")
if mibBuilder.loadTexts:
    lreRedBoxIdentity.setDescription("Applicable to RedBox HSR-PRP A and RedBox HSR-PRP B. One ID is used by one pair of RedBoxes (one configured to A and one configured to B) coupling an HSR ring to a PRP network. The integer value states the value of the path field a RedBox inserts into each frame it receives from its interlink and injects into the HSR ring. When interpreted as binary values, the LSB denotes the configuration of the RedBox (A or B), and the following 3 bits denote the identifier of a RedBox pair.")
_LreEvaluateSupervision_Type = TruthValue
_LreEvaluateSupervision_Object = MibTableColumn
lreEvaluateSupervision = _LreEvaluateSupervision_Object(
    (1, 0, 62439, 2, 21, 0, 1, 0, 1, 1, 16),
    _LreEvaluateSupervision_Type()
)
lreEvaluateSupervision.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    lreEvaluateSupervision.setStatus("current")
if mibBuilder.loadTexts:
    lreEvaluateSupervision.setDescription("True if the LRE evaluates received supervision frames. False if it drops the supervision frames without evaluating. Note: LREs are required to send supervision frames, but reception is optional. Default value is dependent on implementation.")


class _LreNodesTableClear_Type(Integer32):
    """Custom type lreNodesTableClear based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1)
        )
    )
    namedValues = NamedValues(
        *(("noOp", 0),
          ("clearNodeTable", 1))
    )


_LreNodesTableClear_Type.__name__ = "Integer32"
_LreNodesTableClear_Object = MibTableColumn
lreNodesTableClear = _LreNodesTableClear_Object(
    (1, 0, 62439, 2, 21, 0, 1, 0, 1, 1, 17),
    _LreNodesTableClear_Type()
)
lreNodesTableClear.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    lreNodesTableClear.setStatus("current")
if mibBuilder.loadTexts:
    lreNodesTableClear.setDescription("specifies that the Node Table is to be cleared")


class _LreProxyNodeTableClear_Type(Integer32):
    """Custom type lreProxyNodeTableClear based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1)
        )
    )
    namedValues = NamedValues(
        *(("noOp", 0),
          ("clearProxyNodeTable", 1))
    )


_LreProxyNodeTableClear_Type.__name__ = "Integer32"
_LreProxyNodeTableClear_Object = MibTableColumn
lreProxyNodeTableClear = _LreProxyNodeTableClear_Object(
    (1, 0, 62439, 2, 21, 0, 1, 0, 1, 1, 18),
    _LreProxyNodeTableClear_Type()
)
lreProxyNodeTableClear.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    lreProxyNodeTableClear.setStatus("current")
if mibBuilder.loadTexts:
    lreProxyNodeTableClear.setDescription("specifies that the Proxy Node Table is to be cleared")


class _LreDupListResideMaxTime_Type(SecondFraction):
    """Custom type lreDupListResideMaxTime based on SecondFraction"""
    defaultValue = 26214


_LreDupListResideMaxTime_Type.__name__ = "SecondFraction"
_LreDupListResideMaxTime_Object = MibTableColumn
lreDupListResideMaxTime = _LreDupListResideMaxTime_Object(
    (1, 0, 62439, 2, 21, 0, 1, 0, 1, 1, 19),
    _LreDupListResideMaxTime_Type()
)
lreDupListResideMaxTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    lreDupListResideMaxTime.setStatus("current")
if mibBuilder.loadTexts:
    lreDupListResideMaxTime.setUnits("binaryFractionOfSecond")
if mibBuilder.loadTexts:
    lreDupListResideMaxTime.setDescription("the longest time an entry may reside in the duplicates list, expressed as the number of seconds multiplied by 65536; the default value is 26214 x 15 us, or 400 ms; too low a value can cause broadcast storms")
_LreStatistics_ObjectIdentity = ObjectIdentity
lreStatistics = _LreStatistics_ObjectIdentity(
    (1, 0, 62439, 2, 21, 1)
)
_LreStatisticsInterfaceGroup_ObjectIdentity = ObjectIdentity
lreStatisticsInterfaceGroup = _LreStatisticsInterfaceGroup_ObjectIdentity(
    (1, 0, 62439, 2, 21, 1, 1)
)
_LreStatisticsInterfaces_ObjectIdentity = ObjectIdentity
lreStatisticsInterfaces = _LreStatisticsInterfaces_ObjectIdentity(
    (1, 0, 62439, 2, 21, 1, 1, 0)
)
_LreInterfaceStatsTable_Object = MibTable
lreInterfaceStatsTable = _LreInterfaceStatsTable_Object(
    (1, 0, 62439, 2, 21, 1, 1, 0, 1)
)
if mibBuilder.loadTexts:
    lreInterfaceStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    lreInterfaceStatsTable.setDescription("list of PRP/HSR LREs. Each entry corresponds to one PRP/HSR Link Redundancy Entity (LRE), each representing a pair of LAN ports A and B and a port C towards the application/interlink. Basic devices supporting PRP/HSR may have only one LRE and thus one entry in the table, while more complex devices may have several entries for multiple LREs.")
_LreInterfaceStatsEntry_Object = MibTableRow
lreInterfaceStatsEntry = _LreInterfaceStatsEntry_Object(
    (1, 0, 62439, 2, 21, 1, 1, 0, 1, 1)
)
lreInterfaceStatsEntry.setIndexNames(
    (0, "IEC-62439-3-MIB", "lreInterfaceStatsIndex"),
)
if mibBuilder.loadTexts:
    lreInterfaceStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    lreInterfaceStatsEntry.setDescription("An entry containing management information applicable to a particular LRE.")
_LreInterfaceStatsIndex_Type = Unsigned32
_LreInterfaceStatsIndex_Object = MibTableColumn
lreInterfaceStatsIndex = _LreInterfaceStatsIndex_Object(
    (1, 0, 62439, 2, 21, 1, 1, 0, 1, 1, 1),
    _LreInterfaceStatsIndex_Type()
)
lreInterfaceStatsIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    lreInterfaceStatsIndex.setStatus("current")
if mibBuilder.loadTexts:
    lreInterfaceStatsIndex.setDescription("A unique value for each LRE.")
_LreCntTxA_Type = Counter32
_LreCntTxA_Object = MibTableColumn
lreCntTxA = _LreCntTxA_Object(
    (1, 0, 62439, 2, 21, 1, 1, 0, 1, 1, 2),
    _LreCntTxA_Type()
)
lreCntTxA.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lreCntTxA.setStatus("current")
if mibBuilder.loadTexts:
    lreCntTxA.setDescription("number of frames sent over port A that are HSR tagged or fitted with a PRP Redundancy Control Trailer. Only frames that are HSR tagged or do have a PRP RCT are counted. A frame aborted during the transmission is not counted. Initial value = 0.")
_LreCntTxB_Type = Counter32
_LreCntTxB_Object = MibTableColumn
lreCntTxB = _LreCntTxB_Object(
    (1, 0, 62439, 2, 21, 1, 1, 0, 1, 1, 3),
    _LreCntTxB_Type()
)
lreCntTxB.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lreCntTxB.setStatus("current")
if mibBuilder.loadTexts:
    lreCntTxB.setDescription("number of frames sent over port B that are HSR tagged or fitted with a PRP Redundancy Control Trailer. Only frames that are HSR tagged or do have a PRP RCT are counted. A frame aborted during the transmission is not counted. Initial value = 0.")
_LreCntTxC_Type = Counter32
_LreCntTxC_Object = MibTableColumn
lreCntTxC = _LreCntTxC_Object(
    (1, 0, 62439, 2, 21, 1, 1, 0, 1, 1, 4),
    _LreCntTxC_Type()
)
lreCntTxC.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lreCntTxC.setStatus("current")
if mibBuilder.loadTexts:
    lreCntTxC.setDescription("number of frames sent towards the application interface of the DANP or DANH or over the interlink of the RedBox. Frames with and without PRP RCT or HSR tag are counted, but not link-local frames. A frame aborted during the transmission is not counted. Initial value = 0.")
_LreCntErrWrongLanA_Type = Counter32
_LreCntErrWrongLanA_Object = MibTableColumn
lreCntErrWrongLanA = _LreCntErrWrongLanA_Object(
    (1, 0, 62439, 2, 21, 1, 1, 0, 1, 1, 5),
    _LreCntErrWrongLanA_Type()
)
lreCntErrWrongLanA.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lreCntErrWrongLanA.setStatus("current")
if mibBuilder.loadTexts:
    lreCntErrWrongLanA.setDescription("number of frames with the wrong LAN identifier received on LRE port A. Initial value = 0. Only applicable to PRP ports.")
_LreCntErrWrongLanB_Type = Counter32
_LreCntErrWrongLanB_Object = MibTableColumn
lreCntErrWrongLanB = _LreCntErrWrongLanB_Object(
    (1, 0, 62439, 2, 21, 1, 1, 0, 1, 1, 6),
    _LreCntErrWrongLanB_Type()
)
lreCntErrWrongLanB.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lreCntErrWrongLanB.setStatus("current")
if mibBuilder.loadTexts:
    lreCntErrWrongLanB.setDescription("number of frames with the wrong LAN identifier received on LRE port B. Initial value = 0. Only applicable to PRP ports.")
_LreCntErrWrongLanC_Type = Counter32
_LreCntErrWrongLanC_Object = MibTableColumn
lreCntErrWrongLanC = _LreCntErrWrongLanC_Object(
    (1, 0, 62439, 2, 21, 1, 1, 0, 1, 1, 7),
    _LreCntErrWrongLanC_Type()
)
lreCntErrWrongLanC.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lreCntErrWrongLanC.setStatus("current")
if mibBuilder.loadTexts:
    lreCntErrWrongLanC.setDescription("number of frames with the wrong LAN identifier received on the interlink of a RedBox. Only applicable to HSR RedBoxes in HSR-PRP configuration (hsrredboxprpa and hsrredboxprpb).")
_LreCntRxA_Type = Counter32
_LreCntRxA_Object = MibTableColumn
lreCntRxA = _LreCntRxA_Object(
    (1, 0, 62439, 2, 21, 1, 1, 0, 1, 1, 8),
    _LreCntRxA_Type()
)
lreCntRxA.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lreCntRxA.setStatus("current")
if mibBuilder.loadTexts:
    lreCntRxA.setDescription("number of frames received on a LRE port A. Only frames that are HSR tagged or fitted with a PRP Redundancy Control Trailer are counted. Frames that are not forwarded anywhere (e.g. because the sender of the frame is in the proxy node table) are counted, too. Only frames received completely and without error are counted. Initial value = 0.")
_LreCntRxB_Type = Counter32
_LreCntRxB_Object = MibTableColumn
lreCntRxB = _LreCntRxB_Object(
    (1, 0, 62439, 2, 21, 1, 1, 0, 1, 1, 9),
    _LreCntRxB_Type()
)
lreCntRxB.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lreCntRxB.setStatus("current")
if mibBuilder.loadTexts:
    lreCntRxB.setDescription("number of frames received on a LRE port B. Only frames that are HSR tagged or fitted with a PRP Redundancy Control Trailer are counted. Frames that are not forwarded anywhere (e.g. because the sender of the frame is in the proxy node table) are counted, too. Only frames received completely and without error are counted. Initial value = 0.")
_LreCntRxC_Type = Counter32
_LreCntRxC_Object = MibTableColumn
lreCntRxC = _LreCntRxC_Object(
    (1, 0, 62439, 2, 21, 1, 1, 0, 1, 1, 10),
    _LreCntRxC_Type()
)
lreCntRxC.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lreCntRxC.setStatus("current")
if mibBuilder.loadTexts:
    lreCntRxC.setDescription("number of frames received from the application interface of a DANP or DANH or the number of number of frames received on the interlink of a RedBox. Frames with and without PRP RCT or HSR tag are counted, but not link-local frames. Only frames received completely and without error are counted. Initial value = 0.")
_LreCntErrorsA_Type = Counter32
_LreCntErrorsA_Object = MibTableColumn
lreCntErrorsA = _LreCntErrorsA_Object(
    (1, 0, 62439, 2, 21, 1, 1, 0, 1, 1, 11),
    _LreCntErrorsA_Type()
)
lreCntErrorsA.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lreCntErrorsA.setStatus("current")
if mibBuilder.loadTexts:
    lreCntErrorsA.setDescription("number of frames with errors received on this LRE port A. Initial value 0.")
_LreCntErrorsB_Type = Counter32
_LreCntErrorsB_Object = MibTableColumn
lreCntErrorsB = _LreCntErrorsB_Object(
    (1, 0, 62439, 2, 21, 1, 1, 0, 1, 1, 12),
    _LreCntErrorsB_Type()
)
lreCntErrorsB.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lreCntErrorsB.setStatus("current")
if mibBuilder.loadTexts:
    lreCntErrorsB.setDescription("number of frames with errors received on this LRE port B. Initial value = 0.")
_LreCntErrorsC_Type = Counter32
_LreCntErrorsC_Object = MibTableColumn
lreCntErrorsC = _LreCntErrorsC_Object(
    (1, 0, 62439, 2, 21, 1, 1, 0, 1, 1, 13),
    _LreCntErrorsC_Type()
)
lreCntErrorsC.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lreCntErrorsC.setStatus("current")
if mibBuilder.loadTexts:
    lreCntErrorsC.setDescription("number of frames with errors received on the application interface of a DANP or DANH or on the interlink of a RedBox. Initial value = 0.")
_LreCntNodes_Type = Integer32
_LreCntNodes_Object = MibTableColumn
lreCntNodes = _LreCntNodes_Object(
    (1, 0, 62439, 2, 21, 1, 1, 0, 1, 1, 14),
    _LreCntNodes_Type()
)
lreCntNodes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lreCntNodes.setStatus("current")
if mibBuilder.loadTexts:
    lreCntNodes.setDescription("number of nodes in the Nodes Table.")
_LreCntProxyNodes_Type = Integer32
_LreCntProxyNodes_Object = MibTableColumn
lreCntProxyNodes = _LreCntProxyNodes_Object(
    (1, 0, 62439, 2, 21, 1, 1, 0, 1, 1, 15),
    _LreCntProxyNodes_Type()
)
lreCntProxyNodes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lreCntProxyNodes.setStatus("current")
if mibBuilder.loadTexts:
    lreCntProxyNodes.setDescription("number of nodes in the Proxy Node Table. Only applicable to RedBox. Initial value = 0.")
_LreCntUniqueA_Type = Counter32
_LreCntUniqueA_Object = MibTableColumn
lreCntUniqueA = _LreCntUniqueA_Object(
    (1, 0, 62439, 2, 21, 1, 1, 0, 1, 1, 16),
    _LreCntUniqueA_Type()
)
lreCntUniqueA.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lreCntUniqueA.setStatus("current")
if mibBuilder.loadTexts:
    lreCntUniqueA.setDescription("number of entries in the duplicate detection mechanism on port A for which no duplicate was received. Initial value = 0.")
_LreCntUniqueB_Type = Counter32
_LreCntUniqueB_Object = MibTableColumn
lreCntUniqueB = _LreCntUniqueB_Object(
    (1, 0, 62439, 2, 21, 1, 1, 0, 1, 1, 17),
    _LreCntUniqueB_Type()
)
lreCntUniqueB.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lreCntUniqueB.setStatus("current")
if mibBuilder.loadTexts:
    lreCntUniqueB.setDescription("number of entries in the duplicate detection mechanism on port B for which no duplicate was received. Initial value = 0.")
_LreCntUniqueC_Type = Counter32
_LreCntUniqueC_Object = MibTableColumn
lreCntUniqueC = _LreCntUniqueC_Object(
    (1, 0, 62439, 2, 21, 1, 1, 0, 1, 1, 18),
    _LreCntUniqueC_Type()
)
lreCntUniqueC.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lreCntUniqueC.setStatus("current")
if mibBuilder.loadTexts:
    lreCntUniqueC.setDescription("number of entries in the duplicate detection mechanism on the application interface of the DAN or the interlink of the RedBox for which no duplicate was received. Initial value = 0.")
_LreCntDuplicateA_Type = Counter32
_LreCntDuplicateA_Object = MibTableColumn
lreCntDuplicateA = _LreCntDuplicateA_Object(
    (1, 0, 62439, 2, 21, 1, 1, 0, 1, 1, 19),
    _LreCntDuplicateA_Type()
)
lreCntDuplicateA.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lreCntDuplicateA.setStatus("current")
if mibBuilder.loadTexts:
    lreCntDuplicateA.setDescription("number of entries in the duplicate detection mechanism on port A for which one single duplicate was received. Initial value 0.")
_LreCntDuplicateB_Type = Counter32
_LreCntDuplicateB_Object = MibTableColumn
lreCntDuplicateB = _LreCntDuplicateB_Object(
    (1, 0, 62439, 2, 21, 1, 1, 0, 1, 1, 20),
    _LreCntDuplicateB_Type()
)
lreCntDuplicateB.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lreCntDuplicateB.setStatus("current")
if mibBuilder.loadTexts:
    lreCntDuplicateB.setDescription("number of entries in the duplicate detection mechanism on port B for which one single duplicate was received. Initial value 0.")
_LreCntDuplicateC_Type = Counter32
_LreCntDuplicateC_Object = MibTableColumn
lreCntDuplicateC = _LreCntDuplicateC_Object(
    (1, 0, 62439, 2, 21, 1, 1, 0, 1, 1, 21),
    _LreCntDuplicateC_Type()
)
lreCntDuplicateC.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lreCntDuplicateC.setStatus("current")
if mibBuilder.loadTexts:
    lreCntDuplicateC.setDescription("number of entries in the duplicate detection mechanism on the application interface of the DAN or the interlink of the RedBox for which one single duplicate was received. Initial value 0.")
_LreCntMultiA_Type = Counter32
_LreCntMultiA_Object = MibTableColumn
lreCntMultiA = _LreCntMultiA_Object(
    (1, 0, 62439, 2, 21, 1, 1, 0, 1, 1, 22),
    _LreCntMultiA_Type()
)
lreCntMultiA.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lreCntMultiA.setStatus("current")
if mibBuilder.loadTexts:
    lreCntMultiA.setDescription("number of entries in the duplicate detection mechanism on port A for which more than one duplicate was received. Initial value 0.")
_LreCntMultiB_Type = Counter32
_LreCntMultiB_Object = MibTableColumn
lreCntMultiB = _LreCntMultiB_Object(
    (1, 0, 62439, 2, 21, 1, 1, 0, 1, 1, 23),
    _LreCntMultiB_Type()
)
lreCntMultiB.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lreCntMultiB.setStatus("current")
if mibBuilder.loadTexts:
    lreCntMultiB.setDescription("number of entries in the duplicate detection mechanism on port B for which more than one duplicate was received. Initial value 0.")
_LreCntMultiC_Type = Counter32
_LreCntMultiC_Object = MibTableColumn
lreCntMultiC = _LreCntMultiC_Object(
    (1, 0, 62439, 2, 21, 1, 1, 0, 1, 1, 24),
    _LreCntMultiC_Type()
)
lreCntMultiC.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lreCntMultiC.setStatus("current")
if mibBuilder.loadTexts:
    lreCntMultiC.setDescription("number of entries in the duplicate detection mechanism on the application interface of the DAN or the interlink of the RedBox for which more than one duplicate was received. Initial value = 0.")
_LreCntOwnRxA_Type = Counter32
_LreCntOwnRxA_Object = MibTableColumn
lreCntOwnRxA = _LreCntOwnRxA_Object(
    (1, 0, 62439, 2, 21, 1, 1, 0, 1, 1, 25),
    _LreCntOwnRxA_Type()
)
lreCntOwnRxA.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lreCntOwnRxA.setStatus("current")
if mibBuilder.loadTexts:
    lreCntOwnRxA.setDescription("number of HSR tagged frames received on Port A that originated from this device. Frames originate from this device if the source MAC matches the MAC of the LRE, or if the source MAC appears in the proxy node table (if implemented). Applicable only to HSR. Initial value 0.")
_LreCntOwnRxB_Type = Counter32
_LreCntOwnRxB_Object = MibTableColumn
lreCntOwnRxB = _LreCntOwnRxB_Object(
    (1, 0, 62439, 2, 21, 1, 1, 0, 1, 1, 26),
    _LreCntOwnRxB_Type()
)
lreCntOwnRxB.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lreCntOwnRxB.setStatus("current")
if mibBuilder.loadTexts:
    lreCntOwnRxB.setDescription("number of HSR tagged frames received on Port B that originated from this device. Frames originate from this device if the source MAC matches the MAC of the LRE, or if the source MAC appears in the proxy node table (if implemented). Applicable only to HSR. Initial value 0.")
_LreNodesTable_Object = MibTable
lreNodesTable = _LreNodesTable_Object(
    (1, 0, 62439, 2, 21, 1, 1, 0, 2)
)
if mibBuilder.loadTexts:
    lreNodesTable.setStatus("current")
if mibBuilder.loadTexts:
    lreNodesTable.setDescription("The node table (if it exists on that node) contains information about all remote LRE, which advertised themselves through supervision frames")
_LreNodesEntry_Object = MibTableRow
lreNodesEntry = _LreNodesEntry_Object(
    (1, 0, 62439, 2, 21, 1, 1, 0, 2, 1)
)
lreNodesEntry.setIndexNames(
    (0, "IEC-62439-3-MIB", "lreInterfaceStatsIndex"),
    (0, "IEC-62439-3-MIB", "lreNodesIndex"),
)
if mibBuilder.loadTexts:
    lreNodesEntry.setStatus("current")
if mibBuilder.loadTexts:
    lreNodesEntry.setDescription("Each entry in the node table (if it exists) contains information about a particular remote LRE registered in the node table, which advertised itself through supervision frames.")
_LreNodesIndex_Type = Unsigned32
_LreNodesIndex_Object = MibTableColumn
lreNodesIndex = _LreNodesIndex_Object(
    (1, 0, 62439, 2, 21, 1, 1, 0, 2, 1, 1),
    _LreNodesIndex_Type()
)
lreNodesIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    lreNodesIndex.setStatus("current")
if mibBuilder.loadTexts:
    lreNodesIndex.setDescription("Unique value for each node in the LRE node table.")
_LreNodesMacAddress_Type = MacAddress
_LreNodesMacAddress_Object = MibTableColumn
lreNodesMacAddress = _LreNodesMacAddress_Object(
    (1, 0, 62439, 2, 21, 1, 1, 0, 2, 1, 2),
    _LreNodesMacAddress_Type()
)
lreNodesMacAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lreNodesMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    lreNodesMacAddress.setDescription("Each MAC address corresponds to a single Doubly Attached Node")
_LreTimeLastSeenA_Type = TimeTicks
_LreTimeLastSeenA_Object = MibTableColumn
lreTimeLastSeenA = _LreTimeLastSeenA_Object(
    (1, 0, 62439, 2, 21, 1, 1, 0, 2, 1, 3),
    _LreTimeLastSeenA_Type()
)
lreTimeLastSeenA.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lreTimeLastSeenA.setStatus("current")
if mibBuilder.loadTexts:
    lreTimeLastSeenA.setDescription("Time in TimeTicks (1/100s) since the last frame from this remote LRE was received over LAN A. Initialized with a value of 0 upon node registration in the node table.")
_LreTimeLastSeenB_Type = TimeTicks
_LreTimeLastSeenB_Object = MibTableColumn
lreTimeLastSeenB = _LreTimeLastSeenB_Object(
    (1, 0, 62439, 2, 21, 1, 1, 0, 2, 1, 4),
    _LreTimeLastSeenB_Type()
)
lreTimeLastSeenB.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lreTimeLastSeenB.setStatus("current")
if mibBuilder.loadTexts:
    lreTimeLastSeenB.setDescription("Time in TimeTicks (1/100s) since the last frame from this remote LRE was received over LAN B. Initialized with a value of 0 upon node registration in the node table.")


class _LreRemNodeType_Type(Integer32):
    """Custom type lreRemNodeType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("danp", 0),
          ("redboxp", 1),
          ("vdanp", 2),
          ("danh", 3),
          ("redboxh", 4),
          ("vdanh", 5))
    )


_LreRemNodeType_Type.__name__ = "Integer32"
_LreRemNodeType_Object = MibTableColumn
lreRemNodeType = _LreRemNodeType_Object(
    (1, 0, 62439, 2, 21, 1, 1, 0, 2, 1, 5),
    _LreRemNodeType_Type()
)
lreRemNodeType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lreRemNodeType.setStatus("current")
if mibBuilder.loadTexts:
    lreRemNodeType.setDescription("DAN type, as indicated in the received supervision frame.")
_LreProxyNodeTable_Object = MibTable
lreProxyNodeTable = _LreProxyNodeTable_Object(
    (1, 0, 62439, 2, 21, 1, 1, 0, 3)
)
if mibBuilder.loadTexts:
    lreProxyNodeTable.setStatus("current")
if mibBuilder.loadTexts:
    lreProxyNodeTable.setDescription("The proxy node table (if implemented) contains information about all nodes, for which the LRE acts as a connection to the HSR/PRP network.")
_LreProxyNodeEntry_Object = MibTableRow
lreProxyNodeEntry = _LreProxyNodeEntry_Object(
    (1, 0, 62439, 2, 21, 1, 1, 0, 3, 1)
)
lreProxyNodeEntry.setIndexNames(
    (0, "IEC-62439-3-MIB", "lreInterfaceStatsIndex"),
    (0, "IEC-62439-3-MIB", "lreProxyNodeIndex"),
)
if mibBuilder.loadTexts:
    lreProxyNodeEntry.setStatus("current")
if mibBuilder.loadTexts:
    lreProxyNodeEntry.setDescription("Each entry in the proxy node table contains information about a particular node for which the LRE acts as a connection to the HSR or PRP network.")
_LreProxyNodeIndex_Type = Unsigned32
_LreProxyNodeIndex_Object = MibTableColumn
lreProxyNodeIndex = _LreProxyNodeIndex_Object(
    (1, 0, 62439, 2, 21, 1, 1, 0, 3, 1, 1),
    _LreProxyNodeIndex_Type()
)
lreProxyNodeIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    lreProxyNodeIndex.setStatus("current")
if mibBuilder.loadTexts:
    lreProxyNodeIndex.setDescription("A unique value for each node in the LRE proxy node table.")
_LreProxyNodeMacAddress_Type = MacAddress
_LreProxyNodeMacAddress_Object = MibTableColumn
lreProxyNodeMacAddress = _LreProxyNodeMacAddress_Object(
    (1, 0, 62439, 2, 21, 1, 1, 0, 3, 1, 2),
    _LreProxyNodeMacAddress_Type()
)
lreProxyNodeMacAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lreProxyNodeMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    lreProxyNodeMacAddress.setDescription("Each entry contains information about a particular node for which the LRE acts as a proxy for the HSR PRP network.")
_LinkRedundancyEntityConformance_ObjectIdentity = ObjectIdentity
linkRedundancyEntityConformance = _LinkRedundancyEntityConformance_ObjectIdentity(
    (1, 0, 62439, 2, 22)
)
_LinkRedundancyConformance_ObjectIdentity = ObjectIdentity
linkRedundancyConformance = _LinkRedundancyConformance_ObjectIdentity(
    (1, 0, 62439, 2, 22, 1)
)
_LreGroups_ObjectIdentity = ObjectIdentity
lreGroups = _LreGroups_ObjectIdentity(
    (1, 0, 62439, 2, 22, 1, 1)
)
_LinkRedundancyCompliances_ObjectIdentity = ObjectIdentity
linkRedundancyCompliances = _LinkRedundancyCompliances_ObjectIdentity(
    (1, 0, 62439, 2, 22, 2)
)
_Crp_ObjectIdentity = ObjectIdentity
crp = _Crp_ObjectIdentity(
    (1, 0, 62439, 3)
)
_Brp_ObjectIdentity = ObjectIdentity
brp = _Brp_ObjectIdentity(
    (1, 0, 62439, 4)
)
_Drp_ObjectIdentity = ObjectIdentity
drp = _Drp_ObjectIdentity(
    (1, 0, 62439, 5)
)
_Rrp_ObjectIdentity = ObjectIdentity
rrp = _Rrp_ObjectIdentity(
    (1, 0, 62439, 6)
)
_Ptp_ObjectIdentity = ObjectIdentity
ptp = _Ptp_ObjectIdentity(
    (1, 0, 62439, 7)
)

# Managed Objects groups

lreDefaultGrp = ObjectGroup(
    (1, 0, 62439, 2, 22, 1, 1, 1)
)
lreDefaultGrp.setObjects(
      *(("IEC-62439-3-MIB", "lreManufacturerName"),
        ("IEC-62439-3-MIB", "lreInterfaceCount"),
        ("IEC-62439-3-MIB", "lreRowStatus"),
        ("IEC-62439-3-MIB", "lreNodeType"),
        ("IEC-62439-3-MIB", "lreNodeName"),
        ("IEC-62439-3-MIB", "lreVersionName"),
        ("IEC-62439-3-MIB", "lreMacAddress"),
        ("IEC-62439-3-MIB", "lrePortAdminStateA"),
        ("IEC-62439-3-MIB", "lrePortAdminStateB"),
        ("IEC-62439-3-MIB", "lreLinkStatusA"),
        ("IEC-62439-3-MIB", "lreLinkStatusB"),
        ("IEC-62439-3-MIB", "lreDuplicateDiscard"),
        ("IEC-62439-3-MIB", "lreTransparentReception"),
        ("IEC-62439-3-MIB", "lreHsrLREMode"),
        ("IEC-62439-3-MIB", "lreSwitchingEndNode"),
        ("IEC-62439-3-MIB", "lreRedBoxIdentity"),
        ("IEC-62439-3-MIB", "lreEvaluateSupervision"),
        ("IEC-62439-3-MIB", "lreNodesTableClear"),
        ("IEC-62439-3-MIB", "lreProxyNodeTableClear"),
        ("IEC-62439-3-MIB", "lreDupListResideMaxTime"),
        ("IEC-62439-3-MIB", "lreCntTxA"),
        ("IEC-62439-3-MIB", "lreCntTxB"),
        ("IEC-62439-3-MIB", "lreCntTxC"),
        ("IEC-62439-3-MIB", "lreCntErrWrongLanA"),
        ("IEC-62439-3-MIB", "lreCntErrWrongLanB"),
        ("IEC-62439-3-MIB", "lreCntErrWrongLanC"),
        ("IEC-62439-3-MIB", "lreCntRxA"),
        ("IEC-62439-3-MIB", "lreCntRxB"),
        ("IEC-62439-3-MIB", "lreCntRxC"),
        ("IEC-62439-3-MIB", "lreCntErrorsA"),
        ("IEC-62439-3-MIB", "lreCntErrorsB"),
        ("IEC-62439-3-MIB", "lreCntErrorsC"),
        ("IEC-62439-3-MIB", "lreCntNodes"),
        ("IEC-62439-3-MIB", "lreCntProxyNodes"),
        ("IEC-62439-3-MIB", "lreCntUniqueA"),
        ("IEC-62439-3-MIB", "lreCntUniqueB"),
        ("IEC-62439-3-MIB", "lreCntUniqueC"),
        ("IEC-62439-3-MIB", "lreCntDuplicateA"),
        ("IEC-62439-3-MIB", "lreCntDuplicateB"),
        ("IEC-62439-3-MIB", "lreCntDuplicateC"),
        ("IEC-62439-3-MIB", "lreCntMultiA"),
        ("IEC-62439-3-MIB", "lreCntMultiB"),
        ("IEC-62439-3-MIB", "lreCntMultiC"),
        ("IEC-62439-3-MIB", "lreCntOwnRxA"),
        ("IEC-62439-3-MIB", "lreCntOwnRxB"),
        ("IEC-62439-3-MIB", "lreNodesMacAddress"),
        ("IEC-62439-3-MIB", "lreTimeLastSeenA"),
        ("IEC-62439-3-MIB", "lreTimeLastSeenB"),
        ("IEC-62439-3-MIB", "lreRemNodeType"),
        ("IEC-62439-3-MIB", "lreProxyNodeMacAddress"))
)
if mibBuilder.loadTexts:
    lreDefaultGrp.setStatus("current")
if mibBuilder.loadTexts:
    lreDefaultGrp.setDescription("Objects in the default group")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

linkRedundancyCompliance = ModuleCompliance(
    (1, 0, 62439, 2, 22, 2, 1)
)
linkRedundancyCompliance.setObjects(
    ("IEC-62439-3-MIB", "lreDefaultGrp")
)
if mibBuilder.loadTexts:
    linkRedundancyCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    linkRedundancyCompliance.setDescription("Compliance for support by IEC 62439-3 module")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "IEC-62439-3-MIB",
    **{"SecondFraction": SecondFraction,
       "iec62439": iec62439,
       "mrp": mrp,
       "prp": prp,
       "linkRedundancyEntityNotifications": linkRedundancyEntityNotifications,
       "linkRedundancyEntityObjects": linkRedundancyEntityObjects,
       "lreConfiguration": lreConfiguration,
       "lreConfigurationGeneralGroup": lreConfigurationGeneralGroup,
       "lreManufacturerName": lreManufacturerName,
       "lreInterfaceCount": lreInterfaceCount,
       "lreConfigurationInterfaceGroup": lreConfigurationInterfaceGroup,
       "lreConfigurationInterfaces": lreConfigurationInterfaces,
       "lreInterfaceConfigTable": lreInterfaceConfigTable,
       "lreInterfaceConfigEntry": lreInterfaceConfigEntry,
       "lreInterfaceConfigIndex": lreInterfaceConfigIndex,
       "lreRowStatus": lreRowStatus,
       "lreNodeType": lreNodeType,
       "lreNodeName": lreNodeName,
       "lreVersionName": lreVersionName,
       "lreMacAddress": lreMacAddress,
       "lrePortAdminStateA": lrePortAdminStateA,
       "lrePortAdminStateB": lrePortAdminStateB,
       "lreLinkStatusA": lreLinkStatusA,
       "lreLinkStatusB": lreLinkStatusB,
       "lreDuplicateDiscard": lreDuplicateDiscard,
       "lreTransparentReception": lreTransparentReception,
       "lreHsrLREMode": lreHsrLREMode,
       "lreSwitchingEndNode": lreSwitchingEndNode,
       "lreRedBoxIdentity": lreRedBoxIdentity,
       "lreEvaluateSupervision": lreEvaluateSupervision,
       "lreNodesTableClear": lreNodesTableClear,
       "lreProxyNodeTableClear": lreProxyNodeTableClear,
       "lreDupListResideMaxTime": lreDupListResideMaxTime,
       "lreStatistics": lreStatistics,
       "lreStatisticsInterfaceGroup": lreStatisticsInterfaceGroup,
       "lreStatisticsInterfaces": lreStatisticsInterfaces,
       "lreInterfaceStatsTable": lreInterfaceStatsTable,
       "lreInterfaceStatsEntry": lreInterfaceStatsEntry,
       "lreInterfaceStatsIndex": lreInterfaceStatsIndex,
       "lreCntTxA": lreCntTxA,
       "lreCntTxB": lreCntTxB,
       "lreCntTxC": lreCntTxC,
       "lreCntErrWrongLanA": lreCntErrWrongLanA,
       "lreCntErrWrongLanB": lreCntErrWrongLanB,
       "lreCntErrWrongLanC": lreCntErrWrongLanC,
       "lreCntRxA": lreCntRxA,
       "lreCntRxB": lreCntRxB,
       "lreCntRxC": lreCntRxC,
       "lreCntErrorsA": lreCntErrorsA,
       "lreCntErrorsB": lreCntErrorsB,
       "lreCntErrorsC": lreCntErrorsC,
       "lreCntNodes": lreCntNodes,
       "lreCntProxyNodes": lreCntProxyNodes,
       "lreCntUniqueA": lreCntUniqueA,
       "lreCntUniqueB": lreCntUniqueB,
       "lreCntUniqueC": lreCntUniqueC,
       "lreCntDuplicateA": lreCntDuplicateA,
       "lreCntDuplicateB": lreCntDuplicateB,
       "lreCntDuplicateC": lreCntDuplicateC,
       "lreCntMultiA": lreCntMultiA,
       "lreCntMultiB": lreCntMultiB,
       "lreCntMultiC": lreCntMultiC,
       "lreCntOwnRxA": lreCntOwnRxA,
       "lreCntOwnRxB": lreCntOwnRxB,
       "lreNodesTable": lreNodesTable,
       "lreNodesEntry": lreNodesEntry,
       "lreNodesIndex": lreNodesIndex,
       "lreNodesMacAddress": lreNodesMacAddress,
       "lreTimeLastSeenA": lreTimeLastSeenA,
       "lreTimeLastSeenB": lreTimeLastSeenB,
       "lreRemNodeType": lreRemNodeType,
       "lreProxyNodeTable": lreProxyNodeTable,
       "lreProxyNodeEntry": lreProxyNodeEntry,
       "lreProxyNodeIndex": lreProxyNodeIndex,
       "lreProxyNodeMacAddress": lreProxyNodeMacAddress,
       "linkRedundancyEntityConformance": linkRedundancyEntityConformance,
       "linkRedundancyConformance": linkRedundancyConformance,
       "lreGroups": lreGroups,
       "lreDefaultGrp": lreDefaultGrp,
       "linkRedundancyCompliances": linkRedundancyCompliances,
       "linkRedundancyCompliance": linkRedundancyCompliance,
       "crp": crp,
       "brp": brp,
       "drp": drp,
       "rrp": rrp,
       "ptp": ptp}
)
