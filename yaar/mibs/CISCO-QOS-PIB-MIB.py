# SNMP MIB module (CISCO-QOS-PIB-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-QOS-PIB-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:08:52 2026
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

(ciscoPibToMib,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoPibToMib")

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
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoQosPIBMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1)
)
if mibBuilder.loadTexts:
    ciscoQosPIBMIB.setRevisions(
        ("2007-08-29 00:00",
         "2004-05-03 00:00",
         "2003-02-21 00:00",
         "2002-05-02 00:00",
         "2000-06-16 00:00",
         "2000-05-11 00:00")
    )
if mibBuilder.loadTexts:
    ciscoQosPIBMIB.setLastUpdated("200708290000Z")
if mibBuilder.loadTexts:
    ciscoQosPIBMIB.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    ciscoQosPIBMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wbu@cisco.com")
if mibBuilder.loadTexts:
    ciscoQosPIBMIB.setDescription("The Cisco QOS Policy PIB for provisioning QOS policy.")


# Types definitions


# TEXTUAL-CONVENTIONS



class Dscp(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 63),
    )

    if mibBuilder.loadTexts:
        description = "An integer that is in the range of the DiffServ codepoint values."


class QosLayer2Cos(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 7),
    )

    if mibBuilder.loadTexts:
        description = "An integer that is in the range of the layer 2 CoS values. This corresponds to the 802.1p and ISL CoS values."


class QueueRange(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              8,
              16,
              32,
              64)
        )
    )
    namedValues = NamedValues(
        *(("oneQ", 1),
          ("twoQ", 2),
          ("threeQ", 3),
          ("fourQ", 4),
          ("eightQ", 8),
          ("sixteenQ", 16),
          ("thirtyTwoQ", 32),
          ("sixtyFourQ", 64))
    )

    if mibBuilder.loadTexts:
        description = "An integer that is limited to the number of queues per interface supported by the PIB. Limited to 64 which is the number of codepoints."


class ThresholdSetRange(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              4,
              8)
        )
    )
    namedValues = NamedValues(
        *(("zeroT", 0),
          ("oneT", 1),
          ("twoT", 2),
          ("fourT", 4),
          ("eightT", 8))
    )

    if mibBuilder.loadTexts:
        description = "An integer that is limited to the number of threshold sets per queue supported by the PIB. A threshold set is a collection of parameters describing queue threshold. The parameters of a threshold set depend on the drop mechanism the queue implements. For example, the threshold set for tail-drop comprises a single parameter, the percentage of queue size at which dropping occurs. The threshold set for WRED comprises two parameters; within the range of the two parameters packets are randomly dropped."


class Percent(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )

    if mibBuilder.loadTexts:
        description = "An integer that is in the range of a percent value."


class QosInterfaceQueueType(TextualConvention, Integer32):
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
              18,
              19,
              20,
              21,
              22,
              23,
              24,
              25,
              26,
              27,
              28,
              29,
              30,
              31,
              32,
              33,
              34,
              35,
              36,
              37,
              38,
              39,
              40,
              41,
              42,
              43,
              44,
              45)
        )
    )
    namedValues = NamedValues(
        *(("oneQ1t", 1),
          ("oneQ2t", 2),
          ("oneQ4t", 3),
          ("oneQ8t", 4),
          ("twoQ1t", 5),
          ("twoQ2t", 6),
          ("twoQ4t", 7),
          ("twoQ8t", 8),
          ("threeQ1t", 9),
          ("threeQ2t", 10),
          ("threeQ4t", 11),
          ("threeQ8t", 12),
          ("fourQ1t", 13),
          ("fourQ2t", 14),
          ("fourQ4t", 15),
          ("fourQ8t", 16),
          ("eightQ1t", 17),
          ("eightQ2t", 18),
          ("eightQ4t", 19),
          ("eightQ8t", 20),
          ("sixteenQ1t", 21),
          ("sixteenQ2t", 22),
          ("sixteenQ4t", 23),
          ("sixtyfourQ1t", 24),
          ("sixtyfourQ2t", 25),
          ("sixtyfourQ4t", 26),
          ("oneP1Q0t", 27),
          ("oneP1Q4t", 28),
          ("oneP1Q8t", 29),
          ("oneP2Q1t", 30),
          ("oneP2Q2t", 31),
          ("oneP3Q1t", 32),
          ("oneP7Q8t", 33),
          ("oneP3Q8t", 34),
          ("sixteenQ8t", 35),
          ("oneP15Q8t", 36),
          ("oneP15Q1t", 37),
          ("oneP7Q1t", 38),
          ("oneP31Q1t", 39),
          ("thirtytwoQ1t", 40),
          ("thirtytwoQ8t", 41),
          ("oneP31Q8t", 42),
          ("oneP7Q4t", 43),
          ("oneP3Q4t", 44),
          ("oneP7Q2t", 45))
    )

    if mibBuilder.loadTexts:
        description = "An enumerated type for all the known interface types. The interface types are currently limited to a predefined combination of queues and thresholds such that the product of queues and thresholds does not exceed 64 (i.e., the total number of DSCPs."


class QosInterfaceTypeCapabilities(TextualConvention, Bits):
    status = "current"
    namedValues = NamedValues(
        *(("unspecified", 0),
          ("inputL2Classification", 1),
          ("inputIpClassification", 2),
          ("outputL2Classification", 3),
          ("outputIpClassification", 4),
          ("inputUflowPolicing", 5),
          ("inputAggregatePolicing", 6),
          ("outputUflowPolicing", 7),
          ("outputAggregatePolicing", 8),
          ("policeByMarkingDown", 9),
          ("policeByDropping", 10),
          ("fifo", 11),
          ("wrr", 12),
          ("wfq", 13),
          ("cq", 14),
          ("pq", 15),
          ("cbwfq", 16),
          ("tailDrop", 17),
          ("wred", 18),
          ("inputPortClassification", 19),
          ("outputPortClassification", 20),
          ("inputUflowShaping", 21),
          ("inputAggregateShaping", 22),
          ("outputUflowShaping", 23),
          ("outputAggregateShaping", 24),
          ("pqWrr", 25),
          ("pqCbwfq", 26))
    )
    if mibBuilder.loadTexts:
        description = "An enumeration of interface capabilities. Used by the PDP to select policies and configuration to push to the PEP."


class RoleCombination(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "A Display string consisting of a set of roles concatenated with a '+' character where the roles are in lexicographic order from minimum to maximum."


class PolicyInstanceId(TextualConvention, Unsigned32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "A textual convention for an attribute that is an an unsigned integer index attribute of class. It is used for attributes that exist for the purpose of providing an integer index of an instance. For any integer index that refers to another policy instance, that other policy instance must exist. Furthermore, it is an error to try to delete a policy instance that is referred to by another instance without first deleting the referring instance."


class Unsigned64(TextualConvention, Counter64):
    status = "current"
    if mibBuilder.loadTexts:
        description = "An unsigned 64 bit integer. We use SYNTAX Counter64 for the enconding rules."


# MIB Managed Objects in the order of their OIDs

_QosPIBConformance_ObjectIdentity = ObjectIdentity
qosPIBConformance = _QosPIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 1)
)
_QosPIBCompliances_ObjectIdentity = ObjectIdentity
qosPIBCompliances = _QosPIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 1, 1)
)
_QosPIBGroups_ObjectIdentity = ObjectIdentity
qosPIBGroups = _QosPIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 1, 2)
)
_QosDeviceConfig_ObjectIdentity = ObjectIdentity
qosDeviceConfig = _QosDeviceConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 2)
)
_QosDevicePibIncarnationTable_Object = MibTable
qosDevicePibIncarnationTable = _QosDevicePibIncarnationTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 2, 1)
)
if mibBuilder.loadTexts:
    qosDevicePibIncarnationTable.setStatus("current")
if mibBuilder.loadTexts:
    qosDevicePibIncarnationTable.setDescription("This class contains a single policy instance that identifies the current incarnation of the PIB and the PDP that installed this incarnation. The instance of this class is reported to the PDP at client connect time so that the PDP can (attempt to) ascertain the current state of the PIB.")
_QosDevicePibIncarnationEntry_Object = MibTableRow
qosDevicePibIncarnationEntry = _QosDevicePibIncarnationEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 2, 1, 1)
)
qosDevicePibIncarnationEntry.setIndexNames(
    (0, "CISCO-QOS-PIB-MIB", "qosDeviceIncarnationId"),
)
if mibBuilder.loadTexts:
    qosDevicePibIncarnationEntry.setStatus("current")
if mibBuilder.loadTexts:
    qosDevicePibIncarnationEntry.setDescription("The single policy instance of this class identifies the current incarnation of the PIB and the PDP that installed this incarnation.")
_QosDeviceIncarnationId_Type = PolicyInstanceId
_QosDeviceIncarnationId_Object = MibTableColumn
qosDeviceIncarnationId = _QosDeviceIncarnationId_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 2, 1, 1, 1),
    _QosDeviceIncarnationId_Type()
)
qosDeviceIncarnationId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    qosDeviceIncarnationId.setStatus("current")
if mibBuilder.loadTexts:
    qosDeviceIncarnationId.setDescription("An integer index to identify the instance of the policy class.")
_QosDevicePdpName_Type = DisplayString
_QosDevicePdpName_Object = MibTableColumn
qosDevicePdpName = _QosDevicePdpName_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 2, 1, 1, 2),
    _QosDevicePdpName_Type()
)
qosDevicePdpName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosDevicePdpName.setStatus("current")
if mibBuilder.loadTexts:
    qosDevicePdpName.setDescription("The name of the PDP that installed the current incarnation of the PIB into the device. By default it is the zero length string.")


class _QosDevicePibIncarnation_Type(OctetString):
    """Custom type qosDevicePibIncarnation based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(128, 128),
    )
    fixed_length = 128


_QosDevicePibIncarnation_Type.__name__ = "OctetString"
_QosDevicePibIncarnation_Object = MibTableColumn
qosDevicePibIncarnation = _QosDevicePibIncarnation_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 2, 1, 1, 3),
    _QosDevicePibIncarnation_Type()
)
qosDevicePibIncarnation.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosDevicePibIncarnation.setStatus("current")
if mibBuilder.loadTexts:
    qosDevicePibIncarnation.setDescription("An octet string to identify the current incarnation. It has meaning to the PDP that installed the PIB and perhaps its standby PDPs. By default the empty string.")
_QosDevicePibTtl_Type = Unsigned32
_QosDevicePibTtl_Object = MibTableColumn
qosDevicePibTtl = _QosDevicePibTtl_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 2, 1, 1, 4),
    _QosDevicePibTtl_Type()
)
qosDevicePibTtl.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosDevicePibTtl.setStatus("current")
if mibBuilder.loadTexts:
    qosDevicePibTtl.setDescription("The number of seconds after a client close or TCP timeout for which the PEP continues to enforce the policy in the PIB. After this interval, the PIB is consired expired and the device no longer enforces the policy installed in the PIB.")
_QosDeviceAttributeTable_Object = MibTable
qosDeviceAttributeTable = _QosDeviceAttributeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 2, 2)
)
if mibBuilder.loadTexts:
    qosDeviceAttributeTable.setStatus("current")
if mibBuilder.loadTexts:
    qosDeviceAttributeTable.setDescription("The single instance of this class indicates specific attributes of the device. These include configuration values such as the configured PDP addresses, the maximum message size, and specific device capabilities. The latter include input port-based and output port-based classification and/or policing, support for flow based policing, aggregate based policing, traffic shaping capabilities, etc.")
_QosDeviceAttributeEntry_Object = MibTableRow
qosDeviceAttributeEntry = _QosDeviceAttributeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 2, 2, 1)
)
qosDeviceAttributeEntry.setIndexNames(
    (0, "CISCO-QOS-PIB-MIB", "qosDeviceAttributeId"),
)
if mibBuilder.loadTexts:
    qosDeviceAttributeEntry.setStatus("current")
if mibBuilder.loadTexts:
    qosDeviceAttributeEntry.setDescription("The single instance of this class indicates specific attributes of the device.")
_QosDeviceAttributeId_Type = PolicyInstanceId
_QosDeviceAttributeId_Object = MibTableColumn
qosDeviceAttributeId = _QosDeviceAttributeId_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 2, 2, 1, 1),
    _QosDeviceAttributeId_Type()
)
qosDeviceAttributeId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    qosDeviceAttributeId.setStatus("current")
if mibBuilder.loadTexts:
    qosDeviceAttributeId.setDescription("An integer index to identify the instance of the policy class.")
_QosDevicePepDomain_Type = DisplayString
_QosDevicePepDomain_Object = MibTableColumn
qosDevicePepDomain = _QosDevicePepDomain_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 2, 2, 1, 2),
    _QosDevicePepDomain_Type()
)
qosDevicePepDomain.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosDevicePepDomain.setStatus("current")
if mibBuilder.loadTexts:
    qosDevicePepDomain.setDescription("The QoS domain that this device belongs to. This is configured locally on the device (perhaps by some management protocol such as SNMP). By default, it is the zero-length string.")
_QosDevicePrimaryPdp_Type = IpAddress
_QosDevicePrimaryPdp_Object = MibTableColumn
qosDevicePrimaryPdp = _QosDevicePrimaryPdp_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 2, 2, 1, 3),
    _QosDevicePrimaryPdp_Type()
)
qosDevicePrimaryPdp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosDevicePrimaryPdp.setStatus("current")
if mibBuilder.loadTexts:
    qosDevicePrimaryPdp.setDescription("The address of the PDP configured to be the primary PDP for the device.")
_QosDeviceSecondaryPdp_Type = IpAddress
_QosDeviceSecondaryPdp_Object = MibTableColumn
qosDeviceSecondaryPdp = _QosDeviceSecondaryPdp_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 2, 2, 1, 4),
    _QosDeviceSecondaryPdp_Type()
)
qosDeviceSecondaryPdp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosDeviceSecondaryPdp.setStatus("current")
if mibBuilder.loadTexts:
    qosDeviceSecondaryPdp.setDescription("The address of the PDP configured to be the secondary PDP for the device. An address of zero indicates no secondary is configured.")
_QosDeviceMaxMessageSize_Type = Unsigned32
_QosDeviceMaxMessageSize_Object = MibTableColumn
qosDeviceMaxMessageSize = _QosDeviceMaxMessageSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 2, 2, 1, 5),
    _QosDeviceMaxMessageSize_Type()
)
qosDeviceMaxMessageSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosDeviceMaxMessageSize.setStatus("current")
if mibBuilder.loadTexts:
    qosDeviceMaxMessageSize.setDescription("The maximum size message that this PEP is capable of receiving in bytes. A value of zero means that the maximum message size is unspecified (but does not mean it is unlimited). A message greater than this maximum results in a MessageTooBig error on a 'no commit' REP.")


class _QosDeviceCapabilities_Type(Bits):
    """Custom type qosDeviceCapabilities based on Bits"""
    namedValues = NamedValues(
        *(("unspecified", 0),
          ("layer2Cos", 1),
          ("ipPrecedence", 2),
          ("dscp", 3))
    )

_QosDeviceCapabilities_Type.__name__ = "Bits"
_QosDeviceCapabilities_Object = MibTableColumn
qosDeviceCapabilities = _QosDeviceCapabilities_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 2, 2, 1, 6),
    _QosDeviceCapabilities_Type()
)
qosDeviceCapabilities.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosDeviceCapabilities.setStatus("current")
if mibBuilder.loadTexts:
    qosDeviceCapabilities.setDescription("An enumeration of device capabilities. Used by the PDP to select policies and configuration to push to the PEP.")
_QosInterfaceTypeTable_Object = MibTable
qosInterfaceTypeTable = _QosInterfaceTypeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 2, 3)
)
if mibBuilder.loadTexts:
    qosInterfaceTypeTable.setStatus("current")
if mibBuilder.loadTexts:
    qosInterfaceTypeTable.setDescription("This class describes the interface types of the interfaces that exist on the device. It includes the queue type, role combination and capabilities of interfaces. The PEP does not report which specific interfaces have which characteristics.")
_QosInterfaceTypeEntry_Object = MibTableRow
qosInterfaceTypeEntry = _QosInterfaceTypeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 2, 3, 1)
)
qosInterfaceTypeEntry.setIndexNames(
    (0, "CISCO-QOS-PIB-MIB", "qosInterfaceTypeId"),
)
if mibBuilder.loadTexts:
    qosInterfaceTypeEntry.setStatus("current")
if mibBuilder.loadTexts:
    qosInterfaceTypeEntry.setDescription("An instance of this class describes a role combination for an interface type of an interface that exists on the device.")
_QosInterfaceTypeId_Type = PolicyInstanceId
_QosInterfaceTypeId_Object = MibTableColumn
qosInterfaceTypeId = _QosInterfaceTypeId_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 2, 3, 1, 1),
    _QosInterfaceTypeId_Type()
)
qosInterfaceTypeId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    qosInterfaceTypeId.setStatus("current")
if mibBuilder.loadTexts:
    qosInterfaceTypeId.setDescription("An integer index to identify the instance of the policy class.")
_QosInterfaceQueueType_Type = QosInterfaceQueueType
_QosInterfaceQueueType_Object = MibTableColumn
qosInterfaceQueueType = _QosInterfaceQueueType_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 2, 3, 1, 2),
    _QosInterfaceQueueType_Type()
)
qosInterfaceQueueType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosInterfaceQueueType.setStatus("current")
if mibBuilder.loadTexts:
    qosInterfaceQueueType.setDescription("The interface type in terms of number of queues and thresholds.")
_QosInterfaceTypeRoles_Type = RoleCombination
_QosInterfaceTypeRoles_Object = MibTableColumn
qosInterfaceTypeRoles = _QosInterfaceTypeRoles_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 2, 3, 1, 3),
    _QosInterfaceTypeRoles_Type()
)
qosInterfaceTypeRoles.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosInterfaceTypeRoles.setStatus("current")
if mibBuilder.loadTexts:
    qosInterfaceTypeRoles.setDescription("A combination of roles on at least one interface of type qosInterfaceType.")
_QosInterfaceTypeCapabilities_Type = QosInterfaceTypeCapabilities
_QosInterfaceTypeCapabilities_Object = MibTableColumn
qosInterfaceTypeCapabilities = _QosInterfaceTypeCapabilities_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 2, 3, 1, 4),
    _QosInterfaceTypeCapabilities_Type()
)
qosInterfaceTypeCapabilities.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosInterfaceTypeCapabilities.setStatus("current")
if mibBuilder.loadTexts:
    qosInterfaceTypeCapabilities.setDescription("An enumeration of interface capabilities. Used by the PDP to select policies and configuration to push to the PEP.")
_QosDomainConfig_ObjectIdentity = ObjectIdentity
qosDomainConfig = _QosDomainConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 3)
)
_QosDiffServMappingTable_Object = MibTable
qosDiffServMappingTable = _QosDiffServMappingTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 3, 1)
)
if mibBuilder.loadTexts:
    qosDiffServMappingTable.setStatus("current")
if mibBuilder.loadTexts:
    qosDiffServMappingTable.setDescription("Maps each DSCP to a marked-down DSCP. Also maps each DSCP to an IP precedence and QosLayer2Cos. When configured for the first time, all 64 entries of the table must be specified. Thereafter, instances may be modified (with a delete and install in a single decision) but not deleted unless all instances are deleted.")
_QosDiffServMappingEntry_Object = MibTableRow
qosDiffServMappingEntry = _QosDiffServMappingEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 3, 1, 1)
)
qosDiffServMappingEntry.setIndexNames(
    (0, "CISCO-QOS-PIB-MIB", "qosDscp"),
)
if mibBuilder.loadTexts:
    qosDiffServMappingEntry.setStatus("current")
if mibBuilder.loadTexts:
    qosDiffServMappingEntry.setDescription("An instance of this class represents mappings from a DSCP.")
_QosDscp_Type = Dscp
_QosDscp_Object = MibTableColumn
qosDscp = _QosDscp_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 3, 1, 1, 1),
    _QosDscp_Type()
)
qosDscp.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    qosDscp.setStatus("current")
if mibBuilder.loadTexts:
    qosDscp.setDescription("A DSCP for which this entry contains mappings.")
_QosMarkedDscp_Type = Dscp
_QosMarkedDscp_Object = MibTableColumn
qosMarkedDscp = _QosMarkedDscp_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 3, 1, 1, 2),
    _QosMarkedDscp_Type()
)
qosMarkedDscp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosMarkedDscp.setStatus("current")
if mibBuilder.loadTexts:
    qosMarkedDscp.setDescription("The DSCP to use instead of the qosDscp when the packet is out of profile and hence marked as such.")
_QosL2Cos_Type = QosLayer2Cos
_QosL2Cos_Object = MibTableColumn
qosL2Cos = _QosL2Cos_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 3, 1, 1, 3),
    _QosL2Cos_Type()
)
qosL2Cos.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosL2Cos.setStatus("current")
if mibBuilder.loadTexts:
    qosL2Cos.setDescription("The L2 CoS value to use when mapping this DSCP to layer 2 CoS.")
_QosCosToDscpTable_Object = MibTable
qosCosToDscpTable = _QosCosToDscpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 3, 2)
)
if mibBuilder.loadTexts:
    qosCosToDscpTable.setStatus("current")
if mibBuilder.loadTexts:
    qosCosToDscpTable.setDescription("Maps each of eight CoS values to a DSCP. When configured for the first time, all 8 entries of the table must be specified. Thereafter, instances may be modified (with a delete and install in a single decision) but not deleted unless all instances are deleted.")
_QosCosToDscpEntry_Object = MibTableRow
qosCosToDscpEntry = _QosCosToDscpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 3, 2, 1)
)
qosCosToDscpEntry.setIndexNames(
    (0, "CISCO-QOS-PIB-MIB", "qosCosToDscpCos"),
)
if mibBuilder.loadTexts:
    qosCosToDscpEntry.setStatus("current")
if mibBuilder.loadTexts:
    qosCosToDscpEntry.setDescription("An instance of this class maps a CoS value to a DSCP.")
_QosCosToDscpCos_Type = QosLayer2Cos
_QosCosToDscpCos_Object = MibTableColumn
qosCosToDscpCos = _QosCosToDscpCos_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 3, 2, 1, 1),
    _QosCosToDscpCos_Type()
)
qosCosToDscpCos.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    qosCosToDscpCos.setStatus("current")
if mibBuilder.loadTexts:
    qosCosToDscpCos.setDescription("The L2 CoS value that is being mapped.")
_QosCosToDscpDscp_Type = Dscp
_QosCosToDscpDscp_Object = MibTableColumn
qosCosToDscpDscp = _QosCosToDscpDscp_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 3, 2, 1, 2),
    _QosCosToDscpDscp_Type()
)
qosCosToDscpDscp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosCosToDscpDscp.setStatus("current")
if mibBuilder.loadTexts:
    qosCosToDscpDscp.setDescription("The DSCP value to use when mapping the L2 CoS to a DSCP.")
_QosUnmatchedPolicy_ObjectIdentity = ObjectIdentity
qosUnmatchedPolicy = _QosUnmatchedPolicy_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 4)
)
_QosUnmatchedPolicyTable_Object = MibTable
qosUnmatchedPolicyTable = _QosUnmatchedPolicyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 4, 1)
)
if mibBuilder.loadTexts:
    qosUnmatchedPolicyTable.setStatus("current")
if mibBuilder.loadTexts:
    qosUnmatchedPolicyTable.setDescription("A policy class that specifies what QoS to apply to a packet that does not match any other policy configured for this role combination for a particular direction of traffic.")
_QosUnmatchedPolicyEntry_Object = MibTableRow
qosUnmatchedPolicyEntry = _QosUnmatchedPolicyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 4, 1, 1)
)
qosUnmatchedPolicyEntry.setIndexNames(
    (0, "CISCO-QOS-PIB-MIB", "qosUnmatchedPolicyId"),
)
if mibBuilder.loadTexts:
    qosUnmatchedPolicyEntry.setStatus("current")
if mibBuilder.loadTexts:
    qosUnmatchedPolicyEntry.setDescription("An instance of this class specifies the unmatched policy for a particular role combination for incoming or outgoing traffic.")
_QosUnmatchedPolicyId_Type = PolicyInstanceId
_QosUnmatchedPolicyId_Object = MibTableColumn
qosUnmatchedPolicyId = _QosUnmatchedPolicyId_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 4, 1, 1, 1),
    _QosUnmatchedPolicyId_Type()
)
qosUnmatchedPolicyId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    qosUnmatchedPolicyId.setStatus("current")
if mibBuilder.loadTexts:
    qosUnmatchedPolicyId.setDescription("An integer index to identify the instance of the policy class.")
_QosUnmatchedPolicyRole_Type = RoleCombination
_QosUnmatchedPolicyRole_Object = MibTableColumn
qosUnmatchedPolicyRole = _QosUnmatchedPolicyRole_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 4, 1, 1, 2),
    _QosUnmatchedPolicyRole_Type()
)
qosUnmatchedPolicyRole.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosUnmatchedPolicyRole.setStatus("current")
if mibBuilder.loadTexts:
    qosUnmatchedPolicyRole.setDescription("Role combination for which this instance applies.")


class _QosUnmatchedPolicyDirection_Type(Integer32):
    """Custom type qosUnmatchedPolicyDirection based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1)
        )
    )
    namedValues = NamedValues(
        *(("in", 0),
          ("out", 1))
    )


_QosUnmatchedPolicyDirection_Type.__name__ = "Integer32"
_QosUnmatchedPolicyDirection_Object = MibTableColumn
qosUnmatchedPolicyDirection = _QosUnmatchedPolicyDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 4, 1, 1, 3),
    _QosUnmatchedPolicyDirection_Type()
)
qosUnmatchedPolicyDirection.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosUnmatchedPolicyDirection.setStatus("current")
if mibBuilder.loadTexts:
    qosUnmatchedPolicyDirection.setDescription("The direction of packet flow at the interface in question to which this instance applies.")
_QosUnmatchedPolicyDscp_Type = Dscp
_QosUnmatchedPolicyDscp_Object = MibTableColumn
qosUnmatchedPolicyDscp = _QosUnmatchedPolicyDscp_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 4, 1, 1, 4),
    _QosUnmatchedPolicyDscp_Type()
)
qosUnmatchedPolicyDscp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosUnmatchedPolicyDscp.setStatus("current")
if mibBuilder.loadTexts:
    qosUnmatchedPolicyDscp.setDescription("The DSCP to classify the unmatched packet with. This must be specified even if qosUnmatchedPolicyDscpTrusted is true.")
_QosUnmatchedPolicyDscpTrusted_Type = TruthValue
_QosUnmatchedPolicyDscpTrusted_Object = MibTableColumn
qosUnmatchedPolicyDscpTrusted = _QosUnmatchedPolicyDscpTrusted_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 4, 1, 1, 5),
    _QosUnmatchedPolicyDscpTrusted_Type()
)
qosUnmatchedPolicyDscpTrusted.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosUnmatchedPolicyDscpTrusted.setStatus("current")
if mibBuilder.loadTexts:
    qosUnmatchedPolicyDscpTrusted.setDescription("If this attribute is true, then the Dscp associated with the packet is trusted, i.e., it is assumed to have already been set. In this case, the Dscp is not rewritten with qosUnmatchedPolicyDscp (qosUnmatchedPolicyDscp is ignored) unless this is a non-IP packet and arrives untagged. The packet is still policed as part of its micro flow and its aggregate flow. When a trusted action is applied to an input interface, the Dscp (for an IP packet) or CoS (for a non-IP packet) associated with the packet is the one contained in the packet. When a trusted action is applied to an output interface, the Dscp associated with the packet is the one that is the result of the input classification and policing.")
_QosUnmatchPolMicroFlowPolicerId_Type = PolicyInstanceId
_QosUnmatchPolMicroFlowPolicerId_Object = MibTableColumn
qosUnmatchPolMicroFlowPolicerId = _QosUnmatchPolMicroFlowPolicerId_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 4, 1, 1, 6),
    _QosUnmatchPolMicroFlowPolicerId_Type()
)
qosUnmatchPolMicroFlowPolicerId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosUnmatchPolMicroFlowPolicerId.setStatus("current")
if mibBuilder.loadTexts:
    qosUnmatchPolMicroFlowPolicerId.setDescription("An index identifying the instance of policer to apply to unmatched packets. It must correspond to the integer index of an instance of class qosPolicerTable or be zero. If zero, the microflow is not policed.")
_QosUnmatchedPolicyAggregateId_Type = PolicyInstanceId
_QosUnmatchedPolicyAggregateId_Object = MibTableColumn
qosUnmatchedPolicyAggregateId = _QosUnmatchedPolicyAggregateId_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 4, 1, 1, 7),
    _QosUnmatchedPolicyAggregateId_Type()
)
qosUnmatchedPolicyAggregateId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosUnmatchedPolicyAggregateId.setStatus("current")
if mibBuilder.loadTexts:
    qosUnmatchedPolicyAggregateId.setDescription("An index identifying the aggregate that the packet belongs to. It must correspond to the integer index of an instance of class qosAggregateTable or be zero. If zero, the microflow does not belong to any aggregate and is not policed as part of any aggregate.")
_QosPolicer_ObjectIdentity = ObjectIdentity
qosPolicer = _QosPolicer_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 5)
)
_QosPolicerTable_Object = MibTable
qosPolicerTable = _QosPolicerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 5, 1)
)
if mibBuilder.loadTexts:
    qosPolicerTable.setStatus("current")
if mibBuilder.loadTexts:
    qosPolicerTable.setDescription("A class specifying policing parameters for both microflows and aggregate flows. This table is designed for policing according to a token bucket scheme where an average rate and burst size is specified.")
_QosPolicerEntry_Object = MibTableRow
qosPolicerEntry = _QosPolicerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 5, 1, 1)
)
qosPolicerEntry.setIndexNames(
    (0, "CISCO-QOS-PIB-MIB", "qosPolicerId"),
)
if mibBuilder.loadTexts:
    qosPolicerEntry.setStatus("current")
if mibBuilder.loadTexts:
    qosPolicerEntry.setDescription("An instance of this class specifies a set of policing parameters.")
_QosPolicerId_Type = PolicyInstanceId
_QosPolicerId_Object = MibTableColumn
qosPolicerId = _QosPolicerId_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 5, 1, 1, 1),
    _QosPolicerId_Type()
)
qosPolicerId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    qosPolicerId.setStatus("current")
if mibBuilder.loadTexts:
    qosPolicerId.setDescription("An integer index to identify the instance of the policy class.")
_QosPolicerRate_Type = Unsigned64
_QosPolicerRate_Object = MibTableColumn
qosPolicerRate = _QosPolicerRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 5, 1, 1, 2),
    _QosPolicerRate_Type()
)
qosPolicerRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosPolicerRate.setStatus("current")
if mibBuilder.loadTexts:
    qosPolicerRate.setDescription("The token rate. It is specified in units of bit/s. A rate of zero means that all packets will be out of profile. If the qosPolicerAction is set to drop then this effectively denies any service to packets policed by this policer.")
_QosPolicerNormalBurst_Type = Unsigned32
_QosPolicerNormalBurst_Object = MibTableColumn
qosPolicerNormalBurst = _QosPolicerNormalBurst_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 5, 1, 1, 3),
    _QosPolicerNormalBurst_Type()
)
qosPolicerNormalBurst.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosPolicerNormalBurst.setStatus("current")
if mibBuilder.loadTexts:
    qosPolicerNormalBurst.setDescription("The normal size of a burst in terms of bits.")
_QosPolicerExcessBurst_Type = Unsigned32
_QosPolicerExcessBurst_Object = MibTableColumn
qosPolicerExcessBurst = _QosPolicerExcessBurst_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 5, 1, 1, 4),
    _QosPolicerExcessBurst_Type()
)
qosPolicerExcessBurst.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosPolicerExcessBurst.setStatus("current")
if mibBuilder.loadTexts:
    qosPolicerExcessBurst.setDescription("The excess size of a burst in terms of bits.")


class _QosPolicerAction_Type(Integer32):
    """Custom type qosPolicerAction based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("drop", 0),
          ("mark", 1),
          ("shape", 2))
    )


_QosPolicerAction_Type.__name__ = "Integer32"
_QosPolicerAction_Object = MibTableColumn
qosPolicerAction = _QosPolicerAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 5, 1, 1, 5),
    _QosPolicerAction_Type()
)
qosPolicerAction.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosPolicerAction.setStatus("current")
if mibBuilder.loadTexts:
    qosPolicerAction.setDescription("An indication of how to handle out of profile packets. When the shape action is chosen then traffic is shaped to the rate specified by qosPolicerRate.")
_QosAggregateTable_Object = MibTable
qosAggregateTable = _QosAggregateTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 5, 2)
)
if mibBuilder.loadTexts:
    qosAggregateTable.setStatus("current")
if mibBuilder.loadTexts:
    qosAggregateTable.setDescription("Instances of this class identify aggregate flows and the policer to apply to each.")
_QosAggregateEntry_Object = MibTableRow
qosAggregateEntry = _QosAggregateEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 5, 2, 1)
)
qosAggregateEntry.setIndexNames(
    (0, "CISCO-QOS-PIB-MIB", "qosAggregateId"),
)
if mibBuilder.loadTexts:
    qosAggregateEntry.setStatus("current")
if mibBuilder.loadTexts:
    qosAggregateEntry.setDescription("An instance of this class specifies the policer to apply to an aggregate flow.")
_QosAggregateId_Type = PolicyInstanceId
_QosAggregateId_Object = MibTableColumn
qosAggregateId = _QosAggregateId_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 5, 2, 1, 1),
    _QosAggregateId_Type()
)
qosAggregateId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    qosAggregateId.setStatus("current")
if mibBuilder.loadTexts:
    qosAggregateId.setDescription("An integer index to identify the instance of the policy class.")
_QosAggregatePolicerId_Type = PolicyInstanceId
_QosAggregatePolicerId_Object = MibTableColumn
qosAggregatePolicerId = _QosAggregatePolicerId_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 5, 2, 1, 2),
    _QosAggregatePolicerId_Type()
)
qosAggregatePolicerId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosAggregatePolicerId.setStatus("current")
if mibBuilder.loadTexts:
    qosAggregatePolicerId.setDescription("An index identifying the instance of policer to apply to the aggregate. It must correspond to the integer index of an instance of class qosPolicerTable.")
_QosMacQos_ObjectIdentity = ObjectIdentity
qosMacQos = _QosMacQos_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 6)
)
_QosMacClassificationTable_Object = MibTable
qosMacClassificationTable = _QosMacClassificationTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 6, 1)
)
if mibBuilder.loadTexts:
    qosMacClassificationTable.setStatus("current")
if mibBuilder.loadTexts:
    qosMacClassificationTable.setDescription("A class of MAC/Vlan tuples and their associated CoS values.")
_QosMacClassificationEntry_Object = MibTableRow
qosMacClassificationEntry = _QosMacClassificationEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 6, 1, 1)
)
qosMacClassificationEntry.setIndexNames(
    (0, "CISCO-QOS-PIB-MIB", "qosMacClassificationId"),
)
if mibBuilder.loadTexts:
    qosMacClassificationEntry.setStatus("current")
if mibBuilder.loadTexts:
    qosMacClassificationEntry.setDescription("An instance of this class specifies the mapping of a VLAN and a MAC address to a CoS value.")
_QosMacClassificationId_Type = PolicyInstanceId
_QosMacClassificationId_Object = MibTableColumn
qosMacClassificationId = _QosMacClassificationId_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 6, 1, 1, 1),
    _QosMacClassificationId_Type()
)
qosMacClassificationId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    qosMacClassificationId.setStatus("current")
if mibBuilder.loadTexts:
    qosMacClassificationId.setDescription("An integer index to identify the instance of the policy class.")


class _QosDstMacVlan_Type(Integer32):
    """Custom type qosDstMacVlan based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4095),
    )


_QosDstMacVlan_Type.__name__ = "Integer32"
_QosDstMacVlan_Object = MibTableColumn
qosDstMacVlan = _QosDstMacVlan_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 6, 1, 1, 2),
    _QosDstMacVlan_Type()
)
qosDstMacVlan.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosDstMacVlan.setStatus("current")
if mibBuilder.loadTexts:
    qosDstMacVlan.setDescription("The VLAN of the destination MAC address of the L2 frame.")
_QosDstMacAddress_Type = MacAddress
_QosDstMacAddress_Object = MibTableColumn
qosDstMacAddress = _QosDstMacAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 6, 1, 1, 3),
    _QosDstMacAddress_Type()
)
qosDstMacAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosDstMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    qosDstMacAddress.setDescription("The destination MAC address of the L2 frame.")
_QosDstMacCos_Type = QosLayer2Cos
_QosDstMacCos_Object = MibTableColumn
qosDstMacCos = _QosDstMacCos_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 6, 1, 1, 4),
    _QosDstMacCos_Type()
)
qosDstMacCos.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosDstMacCos.setStatus("current")
if mibBuilder.loadTexts:
    qosDstMacCos.setDescription("The CoS to assign the packet with the associated MAC/VLAN tuple. Note that this CoS is overridden by the policies to classify the frame at layer 3 if there are any.")
_QosIpQos_ObjectIdentity = ObjectIdentity
qosIpQos = _QosIpQos_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 7)
)
_QosIpAceTable_Object = MibTable
qosIpAceTable = _QosIpAceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 7, 1)
)
if mibBuilder.loadTexts:
    qosIpAceTable.setStatus("current")
if mibBuilder.loadTexts:
    qosIpAceTable.setDescription("ACE definitions.")
_QosIpAceEntry_Object = MibTableRow
qosIpAceEntry = _QosIpAceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 7, 1, 1)
)
qosIpAceEntry.setIndexNames(
    (0, "CISCO-QOS-PIB-MIB", "qosIpAceId"),
)
if mibBuilder.loadTexts:
    qosIpAceEntry.setStatus("current")
if mibBuilder.loadTexts:
    qosIpAceEntry.setDescription("An instance of this class specifies an ACE.")
_QosIpAceId_Type = PolicyInstanceId
_QosIpAceId_Object = MibTableColumn
qosIpAceId = _QosIpAceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 7, 1, 1, 1),
    _QosIpAceId_Type()
)
qosIpAceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    qosIpAceId.setStatus("current")
if mibBuilder.loadTexts:
    qosIpAceId.setDescription("An integer index to identify the instance of the policy class.")
_QosIpAceDstAddr_Type = IpAddress
_QosIpAceDstAddr_Object = MibTableColumn
qosIpAceDstAddr = _QosIpAceDstAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 7, 1, 1, 2),
    _QosIpAceDstAddr_Type()
)
qosIpAceDstAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosIpAceDstAddr.setStatus("current")
if mibBuilder.loadTexts:
    qosIpAceDstAddr.setDescription("The IP address to match against the packet's destination IP address.")
_QosIpAceDstAddrMask_Type = IpAddress
_QosIpAceDstAddrMask_Object = MibTableColumn
qosIpAceDstAddrMask = _QosIpAceDstAddrMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 7, 1, 1, 3),
    _QosIpAceDstAddrMask_Type()
)
qosIpAceDstAddrMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosIpAceDstAddrMask.setStatus("current")
if mibBuilder.loadTexts:
    qosIpAceDstAddrMask.setDescription("A mask for the matching of the destination IP address.")
_QosIpAceSrcAddr_Type = IpAddress
_QosIpAceSrcAddr_Object = MibTableColumn
qosIpAceSrcAddr = _QosIpAceSrcAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 7, 1, 1, 4),
    _QosIpAceSrcAddr_Type()
)
qosIpAceSrcAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosIpAceSrcAddr.setStatus("current")
if mibBuilder.loadTexts:
    qosIpAceSrcAddr.setDescription("The IP address to match against the packet's source IP address.")
_QosIpAceSrcAddrMask_Type = IpAddress
_QosIpAceSrcAddrMask_Object = MibTableColumn
qosIpAceSrcAddrMask = _QosIpAceSrcAddrMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 7, 1, 1, 5),
    _QosIpAceSrcAddrMask_Type()
)
qosIpAceSrcAddrMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosIpAceSrcAddrMask.setStatus("current")
if mibBuilder.loadTexts:
    qosIpAceSrcAddrMask.setDescription("A mask for the matching of the source IP address.")
_QosIpAceDscpMin_Type = Dscp
_QosIpAceDscpMin_Object = MibTableColumn
qosIpAceDscpMin = _QosIpAceDscpMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 7, 1, 1, 6),
    _QosIpAceDscpMin_Type()
)
qosIpAceDscpMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosIpAceDscpMin.setStatus("current")
if mibBuilder.loadTexts:
    qosIpAceDscpMin.setDescription("The minimum value that the DSCP in the packet can have and match this ACE.")
_QosIpAceDscpMax_Type = Dscp
_QosIpAceDscpMax_Object = MibTableColumn
qosIpAceDscpMax = _QosIpAceDscpMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 7, 1, 1, 7),
    _QosIpAceDscpMax_Type()
)
qosIpAceDscpMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosIpAceDscpMax.setStatus("current")
if mibBuilder.loadTexts:
    qosIpAceDscpMax.setDescription("The maximum value that the DSCP in the packet can have and match this ACE.")


class _QosIpAceProtocol_Type(Integer32):
    """Custom type qosIpAceProtocol based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_QosIpAceProtocol_Type.__name__ = "Integer32"
_QosIpAceProtocol_Object = MibTableColumn
qosIpAceProtocol = _QosIpAceProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 7, 1, 1, 8),
    _QosIpAceProtocol_Type()
)
qosIpAceProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosIpAceProtocol.setStatus("current")
if mibBuilder.loadTexts:
    qosIpAceProtocol.setDescription("The IP protocol to match against the packet's protocol. A value of zero means match all.")


class _QosIpAceDstL4PortMin_Type(Integer32):
    """Custom type qosIpAceDstL4PortMin based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_QosIpAceDstL4PortMin_Type.__name__ = "Integer32"
_QosIpAceDstL4PortMin_Object = MibTableColumn
qosIpAceDstL4PortMin = _QosIpAceDstL4PortMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 7, 1, 1, 9),
    _QosIpAceDstL4PortMin_Type()
)
qosIpAceDstL4PortMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosIpAceDstL4PortMin.setStatus("current")
if mibBuilder.loadTexts:
    qosIpAceDstL4PortMin.setDescription("The minimum value that the packet's layer 4 dest port number can have and match this ACE.")


class _QosIpAceDstL4PortMax_Type(Integer32):
    """Custom type qosIpAceDstL4PortMax based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_QosIpAceDstL4PortMax_Type.__name__ = "Integer32"
_QosIpAceDstL4PortMax_Object = MibTableColumn
qosIpAceDstL4PortMax = _QosIpAceDstL4PortMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 7, 1, 1, 10),
    _QosIpAceDstL4PortMax_Type()
)
qosIpAceDstL4PortMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosIpAceDstL4PortMax.setStatus("current")
if mibBuilder.loadTexts:
    qosIpAceDstL4PortMax.setDescription("The maximum value that the packet's layer 4 dest port number can have and match this ACE.")


class _QosIpAceSrcL4PortMin_Type(Integer32):
    """Custom type qosIpAceSrcL4PortMin based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_QosIpAceSrcL4PortMin_Type.__name__ = "Integer32"
_QosIpAceSrcL4PortMin_Object = MibTableColumn
qosIpAceSrcL4PortMin = _QosIpAceSrcL4PortMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 7, 1, 1, 11),
    _QosIpAceSrcL4PortMin_Type()
)
qosIpAceSrcL4PortMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosIpAceSrcL4PortMin.setStatus("current")
if mibBuilder.loadTexts:
    qosIpAceSrcL4PortMin.setDescription("The minimum value that the packet's layer 4 source port number can have and match this ACE.")


class _QosIpAceSrcL4PortMax_Type(Integer32):
    """Custom type qosIpAceSrcL4PortMax based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_QosIpAceSrcL4PortMax_Type.__name__ = "Integer32"
_QosIpAceSrcL4PortMax_Object = MibTableColumn
qosIpAceSrcL4PortMax = _QosIpAceSrcL4PortMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 7, 1, 1, 12),
    _QosIpAceSrcL4PortMax_Type()
)
qosIpAceSrcL4PortMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosIpAceSrcL4PortMax.setStatus("current")
if mibBuilder.loadTexts:
    qosIpAceSrcL4PortMax.setDescription("The maximum value that the packet's layer 4 source port number can have and match this ACE.")
_QosIpAcePermit_Type = TruthValue
_QosIpAcePermit_Object = MibTableColumn
qosIpAcePermit = _QosIpAcePermit_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 7, 1, 1, 13),
    _QosIpAcePermit_Type()
)
qosIpAcePermit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosIpAcePermit.setStatus("current")
if mibBuilder.loadTexts:
    qosIpAcePermit.setDescription("If the packet matches this ACE and the value of this attribute is true, then the matching process terminates and the QoS associated with this ACE (indirectly through the ACL) is applied to the packet. If the value of this attribute is false, then no more ACEs in this ACL are compared to this packet and matching continues with the first ACE of the next ACL.")
_QosIpAclDefinitionTable_Object = MibTable
qosIpAclDefinitionTable = _QosIpAclDefinitionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 7, 2)
)
if mibBuilder.loadTexts:
    qosIpAclDefinitionTable.setStatus("current")
if mibBuilder.loadTexts:
    qosIpAclDefinitionTable.setDescription("A class that defines a set of ACLs each being an ordered list of ACEs.")
_QosIpAclDefinitionEntry_Object = MibTableRow
qosIpAclDefinitionEntry = _QosIpAclDefinitionEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 7, 2, 1)
)
qosIpAclDefinitionEntry.setIndexNames(
    (0, "CISCO-QOS-PIB-MIB", "qosIpAclDefinitionId"),
)
if mibBuilder.loadTexts:
    qosIpAclDefinitionEntry.setStatus("current")
if mibBuilder.loadTexts:
    qosIpAclDefinitionEntry.setDescription("An instance of this class specifies an ACE in an ACL and its order with respect to other ACEs in the same ACL.")
_QosIpAclDefinitionId_Type = PolicyInstanceId
_QosIpAclDefinitionId_Object = MibTableColumn
qosIpAclDefinitionId = _QosIpAclDefinitionId_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 7, 2, 1, 1),
    _QosIpAclDefinitionId_Type()
)
qosIpAclDefinitionId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    qosIpAclDefinitionId.setStatus("current")
if mibBuilder.loadTexts:
    qosIpAclDefinitionId.setDescription("An integer index to identify the instance of the policy class.")
_QosIpAclId_Type = PolicyInstanceId
_QosIpAclId_Object = MibTableColumn
qosIpAclId = _QosIpAclId_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 7, 2, 1, 2),
    _QosIpAclId_Type()
)
qosIpAclId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosIpAclId.setStatus("current")
if mibBuilder.loadTexts:
    qosIpAclId.setDescription("An index for this ACL. There will be one instance of policy class qosIpAclDefinition with this integer index for each ACE in the ACL per role combination.")
_QosIpAceOrder_Type = Unsigned32
_QosIpAceOrder_Object = MibTableColumn
qosIpAceOrder = _QosIpAceOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 7, 2, 1, 3),
    _QosIpAceOrder_Type()
)
qosIpAceOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosIpAceOrder.setStatus("current")
if mibBuilder.loadTexts:
    qosIpAceOrder.setDescription("An integer that determines the position of this ACE in the ACL. An ACE with a given order is positioned in the access contol list before one with a higher order.")
_QosIpAclDefAceId_Type = PolicyInstanceId
_QosIpAclDefAceId_Object = MibTableColumn
qosIpAclDefAceId = _QosIpAclDefAceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 7, 2, 1, 4),
    _QosIpAclDefAceId_Type()
)
qosIpAclDefAceId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosIpAclDefAceId.setStatus("current")
if mibBuilder.loadTexts:
    qosIpAclDefAceId.setDescription("This attribute specifies the ACE in the qosIpAceTable that is in the ACL specified by qosIpAclId at the position specified by qosIpAceOrder.")
_QosIpAclActionTable_Object = MibTable
qosIpAclActionTable = _QosIpAclActionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 7, 3)
)
if mibBuilder.loadTexts:
    qosIpAclActionTable.setStatus("current")
if mibBuilder.loadTexts:
    qosIpAclActionTable.setDescription("A class that applies a set of ACLs to interfaces specifying, for each interface the order of the ACL with respect to other ACLs applied to the same interface and, for each ACL the action to take for a packet that matches a permit ACE in that ACL. Interfaces are specified abstractly in terms of interface role combinations.")
_QosIpAclActionEntry_Object = MibTableRow
qosIpAclActionEntry = _QosIpAclActionEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 7, 3, 1)
)
qosIpAclActionEntry.setIndexNames(
    (0, "CISCO-QOS-PIB-MIB", "qosIpAclActionId"),
)
if mibBuilder.loadTexts:
    qosIpAclActionEntry.setStatus("current")
if mibBuilder.loadTexts:
    qosIpAclActionEntry.setDescription("An instance of this class applies an ACL to traffic in a particular direction on an interface with a particular role combination, and specifies the action for packets which match the ACL.")
_QosIpAclActionId_Type = PolicyInstanceId
_QosIpAclActionId_Object = MibTableColumn
qosIpAclActionId = _QosIpAclActionId_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 7, 3, 1, 1),
    _QosIpAclActionId_Type()
)
qosIpAclActionId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    qosIpAclActionId.setStatus("current")
if mibBuilder.loadTexts:
    qosIpAclActionId.setDescription("An integer index to identify the instance of the policy class.")
_QosIpAclActAclId_Type = PolicyInstanceId
_QosIpAclActAclId_Object = MibTableColumn
qosIpAclActAclId = _QosIpAclActAclId_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 7, 3, 1, 2),
    _QosIpAclActAclId_Type()
)
qosIpAclActAclId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosIpAclActAclId.setStatus("current")
if mibBuilder.loadTexts:
    qosIpAclActAclId.setDescription("The ACL associated with this action.")
_QosIpAclInterfaceRoles_Type = RoleCombination
_QosIpAclInterfaceRoles_Object = MibTableColumn
qosIpAclInterfaceRoles = _QosIpAclInterfaceRoles_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 7, 3, 1, 3),
    _QosIpAclInterfaceRoles_Type()
)
qosIpAclInterfaceRoles.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosIpAclInterfaceRoles.setStatus("current")
if mibBuilder.loadTexts:
    qosIpAclInterfaceRoles.setDescription("The interfaces to which this ACL applies specified in terms of a set of roles.")


class _QosIpAclInterfaceDirection_Type(Integer32):
    """Custom type qosIpAclInterfaceDirection based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1)
        )
    )
    namedValues = NamedValues(
        *(("in", 0),
          ("out", 1))
    )


_QosIpAclInterfaceDirection_Type.__name__ = "Integer32"
_QosIpAclInterfaceDirection_Object = MibTableColumn
qosIpAclInterfaceDirection = _QosIpAclInterfaceDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 7, 3, 1, 4),
    _QosIpAclInterfaceDirection_Type()
)
qosIpAclInterfaceDirection.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosIpAclInterfaceDirection.setStatus("current")
if mibBuilder.loadTexts:
    qosIpAclInterfaceDirection.setDescription("The direction of packet flow at the interface in question to which this ACL applies.")
_QosIpAclOrder_Type = Unsigned32
_QosIpAclOrder_Object = MibTableColumn
qosIpAclOrder = _QosIpAclOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 7, 3, 1, 5),
    _QosIpAclOrder_Type()
)
qosIpAclOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosIpAclOrder.setStatus("current")
if mibBuilder.loadTexts:
    qosIpAclOrder.setDescription("An integer that determines the order of this ACL in the list of ACLs applied to interfaces of the specified role combination. An ACL with a given order is positioned in the list before one with a higher order.")
_QosIpAclDscp_Type = Dscp
_QosIpAclDscp_Object = MibTableColumn
qosIpAclDscp = _QosIpAclDscp_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 7, 3, 1, 6),
    _QosIpAclDscp_Type()
)
qosIpAclDscp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosIpAclDscp.setStatus("current")
if mibBuilder.loadTexts:
    qosIpAclDscp.setDescription("The DSCP to classify the packet with in the event that the packet matches an ACE in this ACL and the ACE is a permit.")
_QosIpAclDscpTrusted_Type = TruthValue
_QosIpAclDscpTrusted_Object = MibTableColumn
qosIpAclDscpTrusted = _QosIpAclDscpTrusted_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 7, 3, 1, 7),
    _QosIpAclDscpTrusted_Type()
)
qosIpAclDscpTrusted.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosIpAclDscpTrusted.setStatus("current")
if mibBuilder.loadTexts:
    qosIpAclDscpTrusted.setDescription("If this attribute is true, then the Dscp associated with the packet is trusted, i.e., it is assumed to have already been set. In this case, the Dscp is not rewritten with qosIpAclDscp (qosIpAclDscp is ignored). The packet is still policed as part of its micro flow and its aggregate flow. When a trusted action is applied to an input interface, the Dscp associated with the packet is the one contained in the packet. When a trusted action is applied to an output interface, the Dscp associated with the packet is the one that is the result of the input classification and policing.")
_QosIpAclMicroFlowPolicerId_Type = PolicyInstanceId
_QosIpAclMicroFlowPolicerId_Object = MibTableColumn
qosIpAclMicroFlowPolicerId = _QosIpAclMicroFlowPolicerId_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 7, 3, 1, 8),
    _QosIpAclMicroFlowPolicerId_Type()
)
qosIpAclMicroFlowPolicerId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosIpAclMicroFlowPolicerId.setStatus("current")
if mibBuilder.loadTexts:
    qosIpAclMicroFlowPolicerId.setDescription("An index identifying the instance of policer to apply to the microflow. It must correspond to the integer index of an instance of class qosPolicerTableor be zero. If zero, the microflow is not policed.")
_QosIpAclAggregateId_Type = PolicyInstanceId
_QosIpAclAggregateId_Object = MibTableColumn
qosIpAclAggregateId = _QosIpAclAggregateId_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 7, 3, 1, 9),
    _QosIpAclAggregateId_Type()
)
qosIpAclAggregateId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosIpAclAggregateId.setStatus("current")
if mibBuilder.loadTexts:
    qosIpAclAggregateId.setDescription("An index identifying the aggregate that the packet belongs to. It must correspond to the integer index of an instance of class qosAggregateTable or be zero. If zero, the microflow does not belong to any aggregate and is not policed as part of any aggregate.")
_QosIfParameters_ObjectIdentity = ObjectIdentity
qosIfParameters = _QosIfParameters_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 8)
)
_QosIfSchedulingPreferencesTable_Object = MibTable
qosIfSchedulingPreferencesTable = _QosIfSchedulingPreferencesTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 8, 1)
)
if mibBuilder.loadTexts:
    qosIfSchedulingPreferencesTable.setStatus("current")
if mibBuilder.loadTexts:
    qosIfSchedulingPreferencesTable.setDescription("This class specifies the scheduling preference an interface chooses if it supports multiple scheduling types. Higher values are preferred over lower values.")
_QosIfSchedulingPreferenceEntry_Object = MibTableRow
qosIfSchedulingPreferenceEntry = _QosIfSchedulingPreferenceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 8, 1, 1)
)
qosIfSchedulingPreferenceEntry.setIndexNames(
    (0, "CISCO-QOS-PIB-MIB", "qosIfSchedulingPreferenceId"),
)
if mibBuilder.loadTexts:
    qosIfSchedulingPreferenceEntry.setStatus("current")
if mibBuilder.loadTexts:
    qosIfSchedulingPreferenceEntry.setDescription("An instance of this class specifies a scheduling preference for a queue-type on an interface with a particular role combination.")
_QosIfSchedulingPreferenceId_Type = PolicyInstanceId
_QosIfSchedulingPreferenceId_Object = MibTableColumn
qosIfSchedulingPreferenceId = _QosIfSchedulingPreferenceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 8, 1, 1, 1),
    _QosIfSchedulingPreferenceId_Type()
)
qosIfSchedulingPreferenceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    qosIfSchedulingPreferenceId.setStatus("current")
if mibBuilder.loadTexts:
    qosIfSchedulingPreferenceId.setDescription("An integer index to identify the instance of the policy class.")
_QosIfSchedulingRoles_Type = RoleCombination
_QosIfSchedulingRoles_Object = MibTableColumn
qosIfSchedulingRoles = _QosIfSchedulingRoles_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 8, 1, 1, 2),
    _QosIfSchedulingRoles_Type()
)
qosIfSchedulingRoles.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosIfSchedulingRoles.setStatus("current")
if mibBuilder.loadTexts:
    qosIfSchedulingRoles.setDescription("The combination of roles the interface must have for this policy instance to apply to that interface.")


class _QosIfSchedulingPreference_Type(Integer32):
    """Custom type qosIfSchedulingPreference based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 16),
    )


_QosIfSchedulingPreference_Type.__name__ = "Integer32"
_QosIfSchedulingPreference_Object = MibTableColumn
qosIfSchedulingPreference = _QosIfSchedulingPreference_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 8, 1, 1, 3),
    _QosIfSchedulingPreference_Type()
)
qosIfSchedulingPreference.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosIfSchedulingPreference.setStatus("current")
if mibBuilder.loadTexts:
    qosIfSchedulingPreference.setDescription("The preference to use this scheduling discipline and queue type. A higher value means a higher preference. If two disciplines have the same preference the choice is a local decision.")


class _QosIfSchedulingDiscipline_Type(Integer32):
    """Custom type qosIfSchedulingDiscipline based on Integer32"""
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
        *(("weightedFairQueueing", 1),
          ("weightedRoundRobin", 2),
          ("customQueueing", 3),
          ("priorityQueueing", 4),
          ("classBasedWFQ", 5),
          ("fifo", 6),
          ("pqWrr", 7),
          ("pqCbwfq", 8))
    )


_QosIfSchedulingDiscipline_Type.__name__ = "Integer32"
_QosIfSchedulingDiscipline_Object = MibTableColumn
qosIfSchedulingDiscipline = _QosIfSchedulingDiscipline_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 8, 1, 1, 4),
    _QosIfSchedulingDiscipline_Type()
)
qosIfSchedulingDiscipline.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosIfSchedulingDiscipline.setStatus("current")
if mibBuilder.loadTexts:
    qosIfSchedulingDiscipline.setDescription("An enumerate type for all the known scheduling disciplines.")
_QosIfSchedulingQueueType_Type = QosInterfaceQueueType
_QosIfSchedulingQueueType_Object = MibTableColumn
qosIfSchedulingQueueType = _QosIfSchedulingQueueType_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 8, 1, 1, 5),
    _QosIfSchedulingQueueType_Type()
)
qosIfSchedulingQueueType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosIfSchedulingQueueType.setStatus("current")
if mibBuilder.loadTexts:
    qosIfSchedulingQueueType.setDescription("The queue type of this preference.")
_QosIfDropPreferenceTable_Object = MibTable
qosIfDropPreferenceTable = _QosIfDropPreferenceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 8, 2)
)
if mibBuilder.loadTexts:
    qosIfDropPreferenceTable.setStatus("current")
if mibBuilder.loadTexts:
    qosIfDropPreferenceTable.setDescription("This class specifies the preference of the drop mechanism an interface chooses if it supports multiple drop mechanisms. Higher values are preferred over lower values.")
_QosIfDropPreferenceEntry_Object = MibTableRow
qosIfDropPreferenceEntry = _QosIfDropPreferenceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 8, 2, 1)
)
qosIfDropPreferenceEntry.setIndexNames(
    (0, "CISCO-QOS-PIB-MIB", "qosIfDropPreferenceId"),
)
if mibBuilder.loadTexts:
    qosIfDropPreferenceEntry.setStatus("current")
if mibBuilder.loadTexts:
    qosIfDropPreferenceEntry.setDescription("An instance of this class specifies a drop preference for a drop mechanism on an interface with a particular role combination.")
_QosIfDropPreferenceId_Type = PolicyInstanceId
_QosIfDropPreferenceId_Object = MibTableColumn
qosIfDropPreferenceId = _QosIfDropPreferenceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 8, 2, 1, 1),
    _QosIfDropPreferenceId_Type()
)
qosIfDropPreferenceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    qosIfDropPreferenceId.setStatus("current")
if mibBuilder.loadTexts:
    qosIfDropPreferenceId.setDescription("An integer index to identify the instance of the policy class.")
_QosIfDropRoles_Type = RoleCombination
_QosIfDropRoles_Object = MibTableColumn
qosIfDropRoles = _QosIfDropRoles_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 8, 2, 1, 2),
    _QosIfDropRoles_Type()
)
qosIfDropRoles.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosIfDropRoles.setStatus("current")
if mibBuilder.loadTexts:
    qosIfDropRoles.setDescription("The combination of roles the interface must have for this policy instance to apply to that interface.")


class _QosIfDropPreference_Type(Integer32):
    """Custom type qosIfDropPreference based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 16),
    )


_QosIfDropPreference_Type.__name__ = "Integer32"
_QosIfDropPreference_Object = MibTableColumn
qosIfDropPreference = _QosIfDropPreference_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 8, 2, 1, 3),
    _QosIfDropPreference_Type()
)
qosIfDropPreference.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosIfDropPreference.setStatus("current")
if mibBuilder.loadTexts:
    qosIfDropPreference.setDescription("The preference to use this drop mechanism. A higher value means a higher preference. If two mechanisms have the same preference the choice is a local decision.")


class _QosIfDropDiscipline_Type(Integer32):
    """Custom type qosIfDropDiscipline based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("qosIfDropWRED", 1),
          ("qosIfDropTailDrop", 2))
    )


_QosIfDropDiscipline_Type.__name__ = "Integer32"
_QosIfDropDiscipline_Object = MibTableColumn
qosIfDropDiscipline = _QosIfDropDiscipline_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 8, 2, 1, 4),
    _QosIfDropDiscipline_Type()
)
qosIfDropDiscipline.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosIfDropDiscipline.setStatus("current")
if mibBuilder.loadTexts:
    qosIfDropDiscipline.setDescription("An enumerate type for all the known drop mechanisms.")
_QosIfDscpAssignmentTable_Object = MibTable
qosIfDscpAssignmentTable = _QosIfDscpAssignmentTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 8, 3)
)
if mibBuilder.loadTexts:
    qosIfDscpAssignmentTable.setStatus("current")
if mibBuilder.loadTexts:
    qosIfDscpAssignmentTable.setDescription("The assignment of each DSCP to a queue and threshold for each interface queue type.")
_QosIfDscpAssignmentEntry_Object = MibTableRow
qosIfDscpAssignmentEntry = _QosIfDscpAssignmentEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 8, 3, 1)
)
qosIfDscpAssignmentEntry.setIndexNames(
    (0, "CISCO-QOS-PIB-MIB", "qosIfDscpAssignmentId"),
)
if mibBuilder.loadTexts:
    qosIfDscpAssignmentEntry.setStatus("current")
if mibBuilder.loadTexts:
    qosIfDscpAssignmentEntry.setDescription("An instance of this class specifies the queue and threshold set for a packet with a particular DSCP on an interface of a particular type with a particular role combination.")
_QosIfDscpAssignmentId_Type = PolicyInstanceId
_QosIfDscpAssignmentId_Object = MibTableColumn
qosIfDscpAssignmentId = _QosIfDscpAssignmentId_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 8, 3, 1, 1),
    _QosIfDscpAssignmentId_Type()
)
qosIfDscpAssignmentId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    qosIfDscpAssignmentId.setStatus("current")
if mibBuilder.loadTexts:
    qosIfDscpAssignmentId.setDescription("An integer index to identify the instance of the policy class.")
_QosIfDscpRoles_Type = RoleCombination
_QosIfDscpRoles_Object = MibTableColumn
qosIfDscpRoles = _QosIfDscpRoles_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 8, 3, 1, 2),
    _QosIfDscpRoles_Type()
)
qosIfDscpRoles.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosIfDscpRoles.setStatus("current")
if mibBuilder.loadTexts:
    qosIfDscpRoles.setDescription("The role combination the interface must be configured with.")
_QosIfQueueType_Type = QosInterfaceQueueType
_QosIfQueueType_Object = MibTableColumn
qosIfQueueType = _QosIfQueueType_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 8, 3, 1, 3),
    _QosIfQueueType_Type()
)
qosIfQueueType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosIfQueueType.setStatus("current")
if mibBuilder.loadTexts:
    qosIfQueueType.setDescription("The interface queue type to which this row applies.")
_QosIfDscp_Type = Dscp
_QosIfDscp_Object = MibTableColumn
qosIfDscp = _QosIfDscp_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 8, 3, 1, 4),
    _QosIfDscp_Type()
)
qosIfDscp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosIfDscp.setStatus("current")
if mibBuilder.loadTexts:
    qosIfDscp.setDescription("The DSCP to which this row applies.")


class _QosIfQueue_Type(Integer32):
    """Custom type qosIfQueue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 64),
    )


_QosIfQueue_Type.__name__ = "Integer32"
_QosIfQueue_Object = MibTableColumn
qosIfQueue = _QosIfQueue_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 8, 3, 1, 5),
    _QosIfQueue_Type()
)
qosIfQueue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosIfQueue.setStatus("current")
if mibBuilder.loadTexts:
    qosIfQueue.setDescription("The queue to which the DSCP applies for the given interface type.")


class _QosIfThresholdSet_Type(Integer32):
    """Custom type qosIfThresholdSet based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 8),
    )


_QosIfThresholdSet_Type.__name__ = "Integer32"
_QosIfThresholdSet_Object = MibTableColumn
qosIfThresholdSet = _QosIfThresholdSet_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 8, 3, 1, 6),
    _QosIfThresholdSet_Type()
)
qosIfThresholdSet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosIfThresholdSet.setStatus("current")
if mibBuilder.loadTexts:
    qosIfThresholdSet.setDescription("The threshold set of the specified queue to which the DSCP applies for the given interface type.")
_QosIfRedTable_Object = MibTable
qosIfRedTable = _QosIfRedTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 8, 4)
)
if mibBuilder.loadTexts:
    qosIfRedTable.setStatus("current")
if mibBuilder.loadTexts:
    qosIfRedTable.setDescription("A class of lower and upper values for each threshold set in a queue supporting WRED. If the size of the queue for a given threshold is below the lower value then packets assigned to that threshold are always accepted into the queue. If the size of the queue is above upper value then packets are always dropped. If the size of the queue is between the lower and the upper then packets are randomly dropped.")
_QosIfRedEntry_Object = MibTableRow
qosIfRedEntry = _QosIfRedEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 8, 4, 1)
)
qosIfRedEntry.setIndexNames(
    (0, "CISCO-QOS-PIB-MIB", "qosIfRedId"),
)
if mibBuilder.loadTexts:
    qosIfRedEntry.setStatus("current")
if mibBuilder.loadTexts:
    qosIfRedEntry.setDescription("An instance of this class specifies threshold limits for a particular RED threshold of a given threshold set on an interface and with a particular role combination.")
_QosIfRedId_Type = PolicyInstanceId
_QosIfRedId_Object = MibTableColumn
qosIfRedId = _QosIfRedId_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 8, 4, 1, 1),
    _QosIfRedId_Type()
)
qosIfRedId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    qosIfRedId.setStatus("current")
if mibBuilder.loadTexts:
    qosIfRedId.setDescription("An integer index to identify the instance of the policy class.")
_QosIfRedRoles_Type = RoleCombination
_QosIfRedRoles_Object = MibTableColumn
qosIfRedRoles = _QosIfRedRoles_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 8, 4, 1, 2),
    _QosIfRedRoles_Type()
)
qosIfRedRoles.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosIfRedRoles.setStatus("current")
if mibBuilder.loadTexts:
    qosIfRedRoles.setDescription("The role combination the interface must be configured with.")
_QosIfRedNumThresholdSets_Type = ThresholdSetRange
_QosIfRedNumThresholdSets_Object = MibTableColumn
qosIfRedNumThresholdSets = _QosIfRedNumThresholdSets_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 8, 4, 1, 3),
    _QosIfRedNumThresholdSets_Type()
)
qosIfRedNumThresholdSets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosIfRedNumThresholdSets.setStatus("current")
if mibBuilder.loadTexts:
    qosIfRedNumThresholdSets.setDescription("The values in this entry apply only to queues with the number of thresholds specified by this attribute.")


class _QosIfRedThresholdSet_Type(Integer32):
    """Custom type qosIfRedThresholdSet based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 8),
    )


_QosIfRedThresholdSet_Type.__name__ = "Integer32"
_QosIfRedThresholdSet_Object = MibTableColumn
qosIfRedThresholdSet = _QosIfRedThresholdSet_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 8, 4, 1, 4),
    _QosIfRedThresholdSet_Type()
)
qosIfRedThresholdSet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosIfRedThresholdSet.setStatus("current")
if mibBuilder.loadTexts:
    qosIfRedThresholdSet.setDescription("The threshold set to which the lower and upper values apply. It must be in the range 1 through qosIfRedNumThresholdSets. There must be exactly one PRI for each value in this range.")
_QosIfRedThresholdSetLower_Type = Percent
_QosIfRedThresholdSetLower_Object = MibTableColumn
qosIfRedThresholdSetLower = _QosIfRedThresholdSetLower_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 8, 4, 1, 5),
    _QosIfRedThresholdSetLower_Type()
)
qosIfRedThresholdSetLower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosIfRedThresholdSetLower.setStatus("current")
if mibBuilder.loadTexts:
    qosIfRedThresholdSetLower.setDescription("The threshold value below which no packets are dropped.")
_QosIfRedThresholdSetUpper_Type = Percent
_QosIfRedThresholdSetUpper_Object = MibTableColumn
qosIfRedThresholdSetUpper = _QosIfRedThresholdSetUpper_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 8, 4, 1, 6),
    _QosIfRedThresholdSetUpper_Type()
)
qosIfRedThresholdSetUpper.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosIfRedThresholdSetUpper.setStatus("current")
if mibBuilder.loadTexts:
    qosIfRedThresholdSetUpper.setDescription("The threshold value above which all packets are dropped.")
_QosIfTailDropTable_Object = MibTable
qosIfTailDropTable = _QosIfTailDropTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 8, 5)
)
if mibBuilder.loadTexts:
    qosIfTailDropTable.setStatus("current")
if mibBuilder.loadTexts:
    qosIfTailDropTable.setDescription("A class for threshold sets in a queue supporting tail drop. If the size of the queue for a given threshold set is at or below the specified value then packets assigned to that threshold set are always accepted into the queue. If the size of the queue is above the specified value then packets are always dropped.")
_QosIfTailDropEntry_Object = MibTableRow
qosIfTailDropEntry = _QosIfTailDropEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 8, 5, 1)
)
qosIfTailDropEntry.setIndexNames(
    (0, "CISCO-QOS-PIB-MIB", "qosIfTailDropId"),
)
if mibBuilder.loadTexts:
    qosIfTailDropEntry.setStatus("current")
if mibBuilder.loadTexts:
    qosIfTailDropEntry.setDescription("An instance of this class specifies the queue depth for a particular tail-drop threshold set on an interface with a particular role combination.")
_QosIfTailDropId_Type = PolicyInstanceId
_QosIfTailDropId_Object = MibTableColumn
qosIfTailDropId = _QosIfTailDropId_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 8, 5, 1, 1),
    _QosIfTailDropId_Type()
)
qosIfTailDropId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    qosIfTailDropId.setStatus("current")
if mibBuilder.loadTexts:
    qosIfTailDropId.setDescription("An integer index to identify the instance of the policy class.")
_QosIfTailDropRoles_Type = RoleCombination
_QosIfTailDropRoles_Object = MibTableColumn
qosIfTailDropRoles = _QosIfTailDropRoles_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 8, 5, 1, 2),
    _QosIfTailDropRoles_Type()
)
qosIfTailDropRoles.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosIfTailDropRoles.setStatus("current")
if mibBuilder.loadTexts:
    qosIfTailDropRoles.setDescription("The role combination the interface must be configured with.")
_QosIfTailDropNumThresholdSets_Type = ThresholdSetRange
_QosIfTailDropNumThresholdSets_Object = MibTableColumn
qosIfTailDropNumThresholdSets = _QosIfTailDropNumThresholdSets_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 8, 5, 1, 3),
    _QosIfTailDropNumThresholdSets_Type()
)
qosIfTailDropNumThresholdSets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosIfTailDropNumThresholdSets.setStatus("current")
if mibBuilder.loadTexts:
    qosIfTailDropNumThresholdSets.setDescription("The value in this entry applies only to queues with the number of thresholds specified by this attribute.")


class _QosIfTailDropThresholdSet_Type(Integer32):
    """Custom type qosIfTailDropThresholdSet based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 8),
    )


_QosIfTailDropThresholdSet_Type.__name__ = "Integer32"
_QosIfTailDropThresholdSet_Object = MibTableColumn
qosIfTailDropThresholdSet = _QosIfTailDropThresholdSet_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 8, 5, 1, 4),
    _QosIfTailDropThresholdSet_Type()
)
qosIfTailDropThresholdSet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosIfTailDropThresholdSet.setStatus("current")
if mibBuilder.loadTexts:
    qosIfTailDropThresholdSet.setDescription("The threshold set to which the threshold value applies")
_QosIfTailDropThresholdSetValue_Type = Percent
_QosIfTailDropThresholdSetValue_Object = MibTableColumn
qosIfTailDropThresholdSetValue = _QosIfTailDropThresholdSetValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 8, 5, 1, 5),
    _QosIfTailDropThresholdSetValue_Type()
)
qosIfTailDropThresholdSetValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosIfTailDropThresholdSetValue.setStatus("current")
if mibBuilder.loadTexts:
    qosIfTailDropThresholdSetValue.setDescription("The threshold value above which packets are dropped.")
_QosIfWeightsTable_Object = MibTable
qosIfWeightsTable = _QosIfWeightsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 8, 6)
)
if mibBuilder.loadTexts:
    qosIfWeightsTable.setStatus("current")
if mibBuilder.loadTexts:
    qosIfWeightsTable.setDescription("A class of scheduling weights for each queue of an interface that supports weighted round robin scheduling or a mix of priority queueing and weighted round robin. For a queue with N priority queues, the N highest queue numbers are the priority queues with the highest queue number having the highest priority. WRR is applied to the non-priority queues.")
_QosIfWeightsEntry_Object = MibTableRow
qosIfWeightsEntry = _QosIfWeightsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 8, 6, 1)
)
qosIfWeightsEntry.setIndexNames(
    (0, "CISCO-QOS-PIB-MIB", "qosIfWeightsId"),
)
if mibBuilder.loadTexts:
    qosIfWeightsEntry.setStatus("current")
if mibBuilder.loadTexts:
    qosIfWeightsEntry.setDescription("An instance of this class specifies the scheduling weight for a particular queue of an interface with a particular number of queues and with a particular role combination.")
_QosIfWeightsId_Type = PolicyInstanceId
_QosIfWeightsId_Object = MibTableColumn
qosIfWeightsId = _QosIfWeightsId_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 8, 6, 1, 1),
    _QosIfWeightsId_Type()
)
qosIfWeightsId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    qosIfWeightsId.setStatus("current")
if mibBuilder.loadTexts:
    qosIfWeightsId.setDescription("An integer index to identify the instance of the policy class.")
_QosIfWeightsRoles_Type = RoleCombination
_QosIfWeightsRoles_Object = MibTableColumn
qosIfWeightsRoles = _QosIfWeightsRoles_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 8, 6, 1, 2),
    _QosIfWeightsRoles_Type()
)
qosIfWeightsRoles.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosIfWeightsRoles.setStatus("current")
if mibBuilder.loadTexts:
    qosIfWeightsRoles.setDescription("The role combination the interface must be configured with.")
_QosIfWeightsNumQueues_Type = QueueRange
_QosIfWeightsNumQueues_Object = MibTableColumn
qosIfWeightsNumQueues = _QosIfWeightsNumQueues_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 8, 6, 1, 3),
    _QosIfWeightsNumQueues_Type()
)
qosIfWeightsNumQueues.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosIfWeightsNumQueues.setStatus("current")
if mibBuilder.loadTexts:
    qosIfWeightsNumQueues.setDescription("The value of the weight in this instance applies only to interfaces with the number of queues specified by this attribute.")


class _QosIfWeightsQueue_Type(Integer32):
    """Custom type qosIfWeightsQueue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 64),
    )


_QosIfWeightsQueue_Type.__name__ = "Integer32"
_QosIfWeightsQueue_Object = MibTableColumn
qosIfWeightsQueue = _QosIfWeightsQueue_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 8, 6, 1, 4),
    _QosIfWeightsQueue_Type()
)
qosIfWeightsQueue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosIfWeightsQueue.setStatus("current")
if mibBuilder.loadTexts:
    qosIfWeightsQueue.setDescription("The queue to which the weight applies.")
_QosIfWeightsDrainSize_Type = Unsigned32
_QosIfWeightsDrainSize_Object = MibTableColumn
qosIfWeightsDrainSize = _QosIfWeightsDrainSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 8, 6, 1, 5),
    _QosIfWeightsDrainSize_Type()
)
qosIfWeightsDrainSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosIfWeightsDrainSize.setStatus("current")
if mibBuilder.loadTexts:
    qosIfWeightsDrainSize.setDescription("The maximum number of bytes that may be drained from the queue in one cycle. The percentage of the bandwith allocated to this queue can be calculated from this attribute and the sum of the drain sizes of all the non-priority queues of the interface.")
_QosIfWeightsQueueSize_Type = Unsigned32
_QosIfWeightsQueueSize_Object = MibTableColumn
qosIfWeightsQueueSize = _QosIfWeightsQueueSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 8, 6, 1, 6),
    _QosIfWeightsQueueSize_Type()
)
qosIfWeightsQueueSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosIfWeightsQueueSize.setStatus("current")
if mibBuilder.loadTexts:
    qosIfWeightsQueueSize.setDescription("The size of the queue in bytes. Some devices set queue size in terms of packets. These devices must calculate the queue size in packets by assuming an average packet size suitable for the particular interface. Some devices have a fixed size buffer to be shared among all queues. These devices must allocate a fraction of the total buffer space to this queue calculated as the the ratio of the queue size to the sum of the queue sizes for the interface.")

# Managed Objects groups

qosDevicePibIncarnationTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 1, 2, 1)
)
qosDevicePibIncarnationTableGroup.setObjects(
      *(("CISCO-QOS-PIB-MIB", "qosDevicePdpName"),
        ("CISCO-QOS-PIB-MIB", "qosDevicePibIncarnation"),
        ("CISCO-QOS-PIB-MIB", "qosDevicePibTtl"))
)
if mibBuilder.loadTexts:
    qosDevicePibIncarnationTableGroup.setStatus("current")

qosDeviceAttributeTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 1, 2, 2)
)
qosDeviceAttributeTableGroup.setObjects(
      *(("CISCO-QOS-PIB-MIB", "qosDevicePepDomain"),
        ("CISCO-QOS-PIB-MIB", "qosDevicePrimaryPdp"),
        ("CISCO-QOS-PIB-MIB", "qosDeviceSecondaryPdp"),
        ("CISCO-QOS-PIB-MIB", "qosDeviceMaxMessageSize"),
        ("CISCO-QOS-PIB-MIB", "qosDeviceCapabilities"))
)
if mibBuilder.loadTexts:
    qosDeviceAttributeTableGroup.setStatus("current")

qosInterfaceTypeTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 1, 2, 3)
)
qosInterfaceTypeTableGroup.setObjects(
      *(("CISCO-QOS-PIB-MIB", "qosInterfaceQueueType"),
        ("CISCO-QOS-PIB-MIB", "qosInterfaceTypeRoles"),
        ("CISCO-QOS-PIB-MIB", "qosInterfaceTypeCapabilities"))
)
if mibBuilder.loadTexts:
    qosInterfaceTypeTableGroup.setStatus("current")

qosDiffServMappingTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 1, 2, 4)
)
qosDiffServMappingTableGroup.setObjects(
      *(("CISCO-QOS-PIB-MIB", "qosMarkedDscp"),
        ("CISCO-QOS-PIB-MIB", "qosL2Cos"))
)
if mibBuilder.loadTexts:
    qosDiffServMappingTableGroup.setStatus("current")

qosCosToDscpTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 1, 2, 5)
)
qosCosToDscpTableGroup.setObjects(
    ("CISCO-QOS-PIB-MIB", "qosCosToDscpDscp")
)
if mibBuilder.loadTexts:
    qosCosToDscpTableGroup.setStatus("current")

qosUnmatchedPolicyTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 1, 2, 6)
)
qosUnmatchedPolicyTableGroup.setObjects(
      *(("CISCO-QOS-PIB-MIB", "qosUnmatchedPolicyRole"),
        ("CISCO-QOS-PIB-MIB", "qosUnmatchedPolicyDirection"),
        ("CISCO-QOS-PIB-MIB", "qosUnmatchedPolicyDscp"),
        ("CISCO-QOS-PIB-MIB", "qosUnmatchedPolicyDscpTrusted"),
        ("CISCO-QOS-PIB-MIB", "qosUnmatchPolMicroFlowPolicerId"),
        ("CISCO-QOS-PIB-MIB", "qosUnmatchedPolicyAggregateId"))
)
if mibBuilder.loadTexts:
    qosUnmatchedPolicyTableGroup.setStatus("current")

qosPolicerTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 1, 2, 7)
)
qosPolicerTableGroup.setObjects(
      *(("CISCO-QOS-PIB-MIB", "qosPolicerRate"),
        ("CISCO-QOS-PIB-MIB", "qosPolicerNormalBurst"),
        ("CISCO-QOS-PIB-MIB", "qosPolicerExcessBurst"),
        ("CISCO-QOS-PIB-MIB", "qosPolicerAction"))
)
if mibBuilder.loadTexts:
    qosPolicerTableGroup.setStatus("current")

qosAggregateTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 1, 2, 8)
)
qosAggregateTableGroup.setObjects(
    ("CISCO-QOS-PIB-MIB", "qosAggregatePolicerId")
)
if mibBuilder.loadTexts:
    qosAggregateTableGroup.setStatus("current")

qosMacClassificationTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 1, 2, 9)
)
qosMacClassificationTableGroup.setObjects(
      *(("CISCO-QOS-PIB-MIB", "qosDstMacVlan"),
        ("CISCO-QOS-PIB-MIB", "qosDstMacAddress"),
        ("CISCO-QOS-PIB-MIB", "qosDstMacCos"))
)
if mibBuilder.loadTexts:
    qosMacClassificationTableGroup.setStatus("current")

qosIpAceTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 1, 2, 10)
)
qosIpAceTableGroup.setObjects(
      *(("CISCO-QOS-PIB-MIB", "qosIpAceDstAddr"),
        ("CISCO-QOS-PIB-MIB", "qosIpAceDstAddrMask"),
        ("CISCO-QOS-PIB-MIB", "qosIpAceSrcAddr"),
        ("CISCO-QOS-PIB-MIB", "qosIpAceSrcAddrMask"),
        ("CISCO-QOS-PIB-MIB", "qosIpAceDscpMin"),
        ("CISCO-QOS-PIB-MIB", "qosIpAceDscpMax"),
        ("CISCO-QOS-PIB-MIB", "qosIpAceProtocol"),
        ("CISCO-QOS-PIB-MIB", "qosIpAceDstL4PortMin"),
        ("CISCO-QOS-PIB-MIB", "qosIpAceDstL4PortMax"),
        ("CISCO-QOS-PIB-MIB", "qosIpAceSrcL4PortMin"),
        ("CISCO-QOS-PIB-MIB", "qosIpAceSrcL4PortMax"),
        ("CISCO-QOS-PIB-MIB", "qosIpAcePermit"))
)
if mibBuilder.loadTexts:
    qosIpAceTableGroup.setStatus("current")

qosIpAclDefinitionTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 1, 2, 11)
)
qosIpAclDefinitionTableGroup.setObjects(
      *(("CISCO-QOS-PIB-MIB", "qosIpAclId"),
        ("CISCO-QOS-PIB-MIB", "qosIpAceOrder"),
        ("CISCO-QOS-PIB-MIB", "qosIpAclDefAceId"))
)
if mibBuilder.loadTexts:
    qosIpAclDefinitionTableGroup.setStatus("current")

qosIpAclActionTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 1, 2, 12)
)
qosIpAclActionTableGroup.setObjects(
      *(("CISCO-QOS-PIB-MIB", "qosIpAclActAclId"),
        ("CISCO-QOS-PIB-MIB", "qosIpAclInterfaceRoles"),
        ("CISCO-QOS-PIB-MIB", "qosIpAclInterfaceDirection"),
        ("CISCO-QOS-PIB-MIB", "qosIpAclOrder"),
        ("CISCO-QOS-PIB-MIB", "qosIpAclDscp"),
        ("CISCO-QOS-PIB-MIB", "qosIpAclDscpTrusted"),
        ("CISCO-QOS-PIB-MIB", "qosIpAclMicroFlowPolicerId"),
        ("CISCO-QOS-PIB-MIB", "qosIpAclAggregateId"))
)
if mibBuilder.loadTexts:
    qosIpAclActionTableGroup.setStatus("current")

qosIfSchedulingPreferencesTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 1, 2, 13)
)
qosIfSchedulingPreferencesTableGroup.setObjects(
      *(("CISCO-QOS-PIB-MIB", "qosIfSchedulingRoles"),
        ("CISCO-QOS-PIB-MIB", "qosIfSchedulingPreference"),
        ("CISCO-QOS-PIB-MIB", "qosIfSchedulingDiscipline"),
        ("CISCO-QOS-PIB-MIB", "qosIfSchedulingQueueType"))
)
if mibBuilder.loadTexts:
    qosIfSchedulingPreferencesTableGroup.setStatus("current")

qosIfDropPreferenceTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 1, 2, 14)
)
qosIfDropPreferenceTableGroup.setObjects(
      *(("CISCO-QOS-PIB-MIB", "qosIfDropRoles"),
        ("CISCO-QOS-PIB-MIB", "qosIfDropPreference"),
        ("CISCO-QOS-PIB-MIB", "qosIfDropDiscipline"))
)
if mibBuilder.loadTexts:
    qosIfDropPreferenceTableGroup.setStatus("current")

qosIfDscpAssignmentTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 1, 2, 15)
)
qosIfDscpAssignmentTableGroup.setObjects(
      *(("CISCO-QOS-PIB-MIB", "qosIfDscpRoles"),
        ("CISCO-QOS-PIB-MIB", "qosIfQueueType"),
        ("CISCO-QOS-PIB-MIB", "qosIfDscp"),
        ("CISCO-QOS-PIB-MIB", "qosIfQueue"),
        ("CISCO-QOS-PIB-MIB", "qosIfThresholdSet"))
)
if mibBuilder.loadTexts:
    qosIfDscpAssignmentTableGroup.setStatus("current")

qosIfRedTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 1, 2, 16)
)
qosIfRedTableGroup.setObjects(
      *(("CISCO-QOS-PIB-MIB", "qosIfRedRoles"),
        ("CISCO-QOS-PIB-MIB", "qosIfRedNumThresholdSets"),
        ("CISCO-QOS-PIB-MIB", "qosIfRedThresholdSet"),
        ("CISCO-QOS-PIB-MIB", "qosIfRedThresholdSetLower"),
        ("CISCO-QOS-PIB-MIB", "qosIfRedThresholdSetUpper"))
)
if mibBuilder.loadTexts:
    qosIfRedTableGroup.setStatus("current")

qosIfTailDropTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 1, 2, 17)
)
qosIfTailDropTableGroup.setObjects(
      *(("CISCO-QOS-PIB-MIB", "qosIfTailDropRoles"),
        ("CISCO-QOS-PIB-MIB", "qosIfTailDropNumThresholdSets"),
        ("CISCO-QOS-PIB-MIB", "qosIfTailDropThresholdSet"),
        ("CISCO-QOS-PIB-MIB", "qosIfTailDropThresholdSetValue"))
)
if mibBuilder.loadTexts:
    qosIfTailDropTableGroup.setStatus("current")

qosIfWeightsTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 1, 2, 18)
)
qosIfWeightsTableGroup.setObjects(
      *(("CISCO-QOS-PIB-MIB", "qosIfWeightsRoles"),
        ("CISCO-QOS-PIB-MIB", "qosIfWeightsNumQueues"),
        ("CISCO-QOS-PIB-MIB", "qosIfWeightsQueue"),
        ("CISCO-QOS-PIB-MIB", "qosIfWeightsDrainSize"),
        ("CISCO-QOS-PIB-MIB", "qosIfWeightsQueueSize"))
)
if mibBuilder.loadTexts:
    qosIfWeightsTableGroup.setStatus("current")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

qosPIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 18, 2, 1, 1, 1, 1)
)
qosPIBCompliance.setObjects(
      *(("CISCO-QOS-PIB-MIB", "qosDevicePibIncarnationTableGroup"),
        ("CISCO-QOS-PIB-MIB", "qosDeviceAttributeTableGroup"),
        ("CISCO-QOS-PIB-MIB", "qosInterfaceTypeTableGroup"))
)
if mibBuilder.loadTexts:
    qosPIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    qosPIBCompliance.setDescription("The compliance statement for the QOS Policy Derived MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-QOS-PIB-MIB",
    **{"Dscp": Dscp,
       "QosLayer2Cos": QosLayer2Cos,
       "QueueRange": QueueRange,
       "ThresholdSetRange": ThresholdSetRange,
       "Percent": Percent,
       "QosInterfaceQueueType": QosInterfaceQueueType,
       "QosInterfaceTypeCapabilities": QosInterfaceTypeCapabilities,
       "RoleCombination": RoleCombination,
       "PolicyInstanceId": PolicyInstanceId,
       "Unsigned64": Unsigned64,
       "ciscoQosPIBMIB": ciscoQosPIBMIB,
       "qosPIBConformance": qosPIBConformance,
       "qosPIBCompliances": qosPIBCompliances,
       "qosPIBCompliance": qosPIBCompliance,
       "qosPIBGroups": qosPIBGroups,
       "qosDevicePibIncarnationTableGroup": qosDevicePibIncarnationTableGroup,
       "qosDeviceAttributeTableGroup": qosDeviceAttributeTableGroup,
       "qosInterfaceTypeTableGroup": qosInterfaceTypeTableGroup,
       "qosDiffServMappingTableGroup": qosDiffServMappingTableGroup,
       "qosCosToDscpTableGroup": qosCosToDscpTableGroup,
       "qosUnmatchedPolicyTableGroup": qosUnmatchedPolicyTableGroup,
       "qosPolicerTableGroup": qosPolicerTableGroup,
       "qosAggregateTableGroup": qosAggregateTableGroup,
       "qosMacClassificationTableGroup": qosMacClassificationTableGroup,
       "qosIpAceTableGroup": qosIpAceTableGroup,
       "qosIpAclDefinitionTableGroup": qosIpAclDefinitionTableGroup,
       "qosIpAclActionTableGroup": qosIpAclActionTableGroup,
       "qosIfSchedulingPreferencesTableGroup": qosIfSchedulingPreferencesTableGroup,
       "qosIfDropPreferenceTableGroup": qosIfDropPreferenceTableGroup,
       "qosIfDscpAssignmentTableGroup": qosIfDscpAssignmentTableGroup,
       "qosIfRedTableGroup": qosIfRedTableGroup,
       "qosIfTailDropTableGroup": qosIfTailDropTableGroup,
       "qosIfWeightsTableGroup": qosIfWeightsTableGroup,
       "qosDeviceConfig": qosDeviceConfig,
       "qosDevicePibIncarnationTable": qosDevicePibIncarnationTable,
       "qosDevicePibIncarnationEntry": qosDevicePibIncarnationEntry,
       "qosDeviceIncarnationId": qosDeviceIncarnationId,
       "qosDevicePdpName": qosDevicePdpName,
       "qosDevicePibIncarnation": qosDevicePibIncarnation,
       "qosDevicePibTtl": qosDevicePibTtl,
       "qosDeviceAttributeTable": qosDeviceAttributeTable,
       "qosDeviceAttributeEntry": qosDeviceAttributeEntry,
       "qosDeviceAttributeId": qosDeviceAttributeId,
       "qosDevicePepDomain": qosDevicePepDomain,
       "qosDevicePrimaryPdp": qosDevicePrimaryPdp,
       "qosDeviceSecondaryPdp": qosDeviceSecondaryPdp,
       "qosDeviceMaxMessageSize": qosDeviceMaxMessageSize,
       "qosDeviceCapabilities": qosDeviceCapabilities,
       "qosInterfaceTypeTable": qosInterfaceTypeTable,
       "qosInterfaceTypeEntry": qosInterfaceTypeEntry,
       "qosInterfaceTypeId": qosInterfaceTypeId,
       "qosInterfaceQueueType": qosInterfaceQueueType,
       "qosInterfaceTypeRoles": qosInterfaceTypeRoles,
       "qosInterfaceTypeCapabilities": qosInterfaceTypeCapabilities,
       "qosDomainConfig": qosDomainConfig,
       "qosDiffServMappingTable": qosDiffServMappingTable,
       "qosDiffServMappingEntry": qosDiffServMappingEntry,
       "qosDscp": qosDscp,
       "qosMarkedDscp": qosMarkedDscp,
       "qosL2Cos": qosL2Cos,
       "qosCosToDscpTable": qosCosToDscpTable,
       "qosCosToDscpEntry": qosCosToDscpEntry,
       "qosCosToDscpCos": qosCosToDscpCos,
       "qosCosToDscpDscp": qosCosToDscpDscp,
       "qosUnmatchedPolicy": qosUnmatchedPolicy,
       "qosUnmatchedPolicyTable": qosUnmatchedPolicyTable,
       "qosUnmatchedPolicyEntry": qosUnmatchedPolicyEntry,
       "qosUnmatchedPolicyId": qosUnmatchedPolicyId,
       "qosUnmatchedPolicyRole": qosUnmatchedPolicyRole,
       "qosUnmatchedPolicyDirection": qosUnmatchedPolicyDirection,
       "qosUnmatchedPolicyDscp": qosUnmatchedPolicyDscp,
       "qosUnmatchedPolicyDscpTrusted": qosUnmatchedPolicyDscpTrusted,
       "qosUnmatchPolMicroFlowPolicerId": qosUnmatchPolMicroFlowPolicerId,
       "qosUnmatchedPolicyAggregateId": qosUnmatchedPolicyAggregateId,
       "qosPolicer": qosPolicer,
       "qosPolicerTable": qosPolicerTable,
       "qosPolicerEntry": qosPolicerEntry,
       "qosPolicerId": qosPolicerId,
       "qosPolicerRate": qosPolicerRate,
       "qosPolicerNormalBurst": qosPolicerNormalBurst,
       "qosPolicerExcessBurst": qosPolicerExcessBurst,
       "qosPolicerAction": qosPolicerAction,
       "qosAggregateTable": qosAggregateTable,
       "qosAggregateEntry": qosAggregateEntry,
       "qosAggregateId": qosAggregateId,
       "qosAggregatePolicerId": qosAggregatePolicerId,
       "qosMacQos": qosMacQos,
       "qosMacClassificationTable": qosMacClassificationTable,
       "qosMacClassificationEntry": qosMacClassificationEntry,
       "qosMacClassificationId": qosMacClassificationId,
       "qosDstMacVlan": qosDstMacVlan,
       "qosDstMacAddress": qosDstMacAddress,
       "qosDstMacCos": qosDstMacCos,
       "qosIpQos": qosIpQos,
       "qosIpAceTable": qosIpAceTable,
       "qosIpAceEntry": qosIpAceEntry,
       "qosIpAceId": qosIpAceId,
       "qosIpAceDstAddr": qosIpAceDstAddr,
       "qosIpAceDstAddrMask": qosIpAceDstAddrMask,
       "qosIpAceSrcAddr": qosIpAceSrcAddr,
       "qosIpAceSrcAddrMask": qosIpAceSrcAddrMask,
       "qosIpAceDscpMin": qosIpAceDscpMin,
       "qosIpAceDscpMax": qosIpAceDscpMax,
       "qosIpAceProtocol": qosIpAceProtocol,
       "qosIpAceDstL4PortMin": qosIpAceDstL4PortMin,
       "qosIpAceDstL4PortMax": qosIpAceDstL4PortMax,
       "qosIpAceSrcL4PortMin": qosIpAceSrcL4PortMin,
       "qosIpAceSrcL4PortMax": qosIpAceSrcL4PortMax,
       "qosIpAcePermit": qosIpAcePermit,
       "qosIpAclDefinitionTable": qosIpAclDefinitionTable,
       "qosIpAclDefinitionEntry": qosIpAclDefinitionEntry,
       "qosIpAclDefinitionId": qosIpAclDefinitionId,
       "qosIpAclId": qosIpAclId,
       "qosIpAceOrder": qosIpAceOrder,
       "qosIpAclDefAceId": qosIpAclDefAceId,
       "qosIpAclActionTable": qosIpAclActionTable,
       "qosIpAclActionEntry": qosIpAclActionEntry,
       "qosIpAclActionId": qosIpAclActionId,
       "qosIpAclActAclId": qosIpAclActAclId,
       "qosIpAclInterfaceRoles": qosIpAclInterfaceRoles,
       "qosIpAclInterfaceDirection": qosIpAclInterfaceDirection,
       "qosIpAclOrder": qosIpAclOrder,
       "qosIpAclDscp": qosIpAclDscp,
       "qosIpAclDscpTrusted": qosIpAclDscpTrusted,
       "qosIpAclMicroFlowPolicerId": qosIpAclMicroFlowPolicerId,
       "qosIpAclAggregateId": qosIpAclAggregateId,
       "qosIfParameters": qosIfParameters,
       "qosIfSchedulingPreferencesTable": qosIfSchedulingPreferencesTable,
       "qosIfSchedulingPreferenceEntry": qosIfSchedulingPreferenceEntry,
       "qosIfSchedulingPreferenceId": qosIfSchedulingPreferenceId,
       "qosIfSchedulingRoles": qosIfSchedulingRoles,
       "qosIfSchedulingPreference": qosIfSchedulingPreference,
       "qosIfSchedulingDiscipline": qosIfSchedulingDiscipline,
       "qosIfSchedulingQueueType": qosIfSchedulingQueueType,
       "qosIfDropPreferenceTable": qosIfDropPreferenceTable,
       "qosIfDropPreferenceEntry": qosIfDropPreferenceEntry,
       "qosIfDropPreferenceId": qosIfDropPreferenceId,
       "qosIfDropRoles": qosIfDropRoles,
       "qosIfDropPreference": qosIfDropPreference,
       "qosIfDropDiscipline": qosIfDropDiscipline,
       "qosIfDscpAssignmentTable": qosIfDscpAssignmentTable,
       "qosIfDscpAssignmentEntry": qosIfDscpAssignmentEntry,
       "qosIfDscpAssignmentId": qosIfDscpAssignmentId,
       "qosIfDscpRoles": qosIfDscpRoles,
       "qosIfQueueType": qosIfQueueType,
       "qosIfDscp": qosIfDscp,
       "qosIfQueue": qosIfQueue,
       "qosIfThresholdSet": qosIfThresholdSet,
       "qosIfRedTable": qosIfRedTable,
       "qosIfRedEntry": qosIfRedEntry,
       "qosIfRedId": qosIfRedId,
       "qosIfRedRoles": qosIfRedRoles,
       "qosIfRedNumThresholdSets": qosIfRedNumThresholdSets,
       "qosIfRedThresholdSet": qosIfRedThresholdSet,
       "qosIfRedThresholdSetLower": qosIfRedThresholdSetLower,
       "qosIfRedThresholdSetUpper": qosIfRedThresholdSetUpper,
       "qosIfTailDropTable": qosIfTailDropTable,
       "qosIfTailDropEntry": qosIfTailDropEntry,
       "qosIfTailDropId": qosIfTailDropId,
       "qosIfTailDropRoles": qosIfTailDropRoles,
       "qosIfTailDropNumThresholdSets": qosIfTailDropNumThresholdSets,
       "qosIfTailDropThresholdSet": qosIfTailDropThresholdSet,
       "qosIfTailDropThresholdSetValue": qosIfTailDropThresholdSetValue,
       "qosIfWeightsTable": qosIfWeightsTable,
       "qosIfWeightsEntry": qosIfWeightsEntry,
       "qosIfWeightsId": qosIfWeightsId,
       "qosIfWeightsRoles": qosIfWeightsRoles,
       "qosIfWeightsNumQueues": qosIfWeightsNumQueues,
       "qosIfWeightsQueue": qosIfWeightsQueue,
       "qosIfWeightsDrainSize": qosIfWeightsDrainSize,
       "qosIfWeightsQueueSize": qosIfWeightsQueueSize}
)
