# SNMP MIB module (CISCO-QOS-POLICY-CONFIG-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-QOS-POLICY-CONFIG-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:59:16 2026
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

(QosInterfaceQueueType,) = mibBuilder.importSymbols(
    "CISCO-QOS-PIB-MIB",
    "QosInterfaceQueueType")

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
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoQosPolicyConfigMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 159)
)
if mibBuilder.loadTexts:
    ciscoQosPolicyConfigMIB.setRevisions(
        ("2000-11-02 10:30",
         "2000-02-26 19:30")
    )
if mibBuilder.loadTexts:
    ciscoQosPolicyConfigMIB.setLastUpdated("200011021030Z")
if mibBuilder.loadTexts:
    ciscoQosPolicyConfigMIB.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    ciscoQosPolicyConfigMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134, USA Tel: +1 800 553-NETS E-mail: cs-wbu@cisco.com")
if mibBuilder.loadTexts:
    ciscoQosPolicyConfigMIB.setDescription("This MIB module defines managed objects that support the policy source configuration of Quality of Service (QoS) on the device. Terminology : Common Open Policy Service (COPS) : A client/server model for supporting policy control over QoS Signaling Protocols and provisioned QoS resource management, etc. COPS is a query and response protocol that can be used to exchange policy information between a policy server (Policy Decision Point or PDP) and its clients (Policy Enforcement Points or PEPs). Policy Information Base (PIB) : The database of policy information stored in the COPS client device. QoS : The method which attempts to ensure that the network requirements of different applications can be met by giving preferential forwarding treatment to some traffic, perhaps at the expense of other traffic. QoS policy : a set of parameters used to achieve QoS purpose. The device uses these parameters in flow classification, flow scheduling, flow policing and codepoint mutation. RSVP : Resource Reservation Protocol. RSVP is a signaling mechanism that the application will use to signal parameters to the network, so that network can assign QoS for the application data stream. COPS-PR : a COPS client type which supports device's provisioning of QoS policy. COPS-RSVP : a COPS client type which supports device's outsourcing of QoS policy (RSVP). ")


# Types definitions


# TEXTUAL-CONVENTIONS



class QosPolicySource(TextualConvention, Integer32):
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
          ("local", 2),
          ("cops", 3))
    )

    if mibBuilder.loadTexts:
        description = "The source where a device obtains QoS policy. none (1) indicates that there is no QoS policy applied on this device. And this value only can be read and cannot be set by the users. local (2) indicates that the QoS policy is from local device configuration. For example, the QoS policy can be configured through command line interface (CLI). cops (3) indicates that the QoS policy is from a COPS server."


# MIB Managed Objects in the order of their OIDs

_CiscoQosPolicyConfigMIBObjects_ObjectIdentity = ObjectIdentity
ciscoQosPolicyConfigMIBObjects = _CiscoQosPolicyConfigMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 159, 1)
)
_QosPolicyGlobalObjects_ObjectIdentity = ObjectIdentity
qosPolicyGlobalObjects = _QosPolicyGlobalObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 159, 1, 1)
)


class _QosEnabled_Type(TruthValue):
    """Custom type qosEnabled based on TruthValue"""
    defaultValue = 2


_QosEnabled_Type.__name__ = "TruthValue"
_QosEnabled_Object = MibScalar
qosEnabled = _QosEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 159, 1, 1, 1),
    _QosEnabled_Type()
)
qosEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    qosEnabled.setStatus("current")
if mibBuilder.loadTexts:
    qosEnabled.setDescription("Indicates whether the QoS feature is enabled on the device. true(1) means that the QoS feature is enabled on this device. false(2) means that the QoS feature is disabled. All the QoS policy on the device will be ignored.")


class _QosPrAdminPolicySource_Type(QosPolicySource):
    """Custom type qosPrAdminPolicySource based on QosPolicySource"""
    defaultValue = 2


_QosPrAdminPolicySource_Type.__name__ = "QosPolicySource"
_QosPrAdminPolicySource_Object = MibScalar
qosPrAdminPolicySource = _QosPrAdminPolicySource_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 159, 1, 1, 2),
    _QosPrAdminPolicySource_Type()
)
qosPrAdminPolicySource.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    qosPrAdminPolicySource.setStatus("current")
if mibBuilder.loadTexts:
    qosPrAdminPolicySource.setDescription("Indicates the desired source of a device's provisioning of QoS policy for the whole device. Actually, the source of an interface's provisioning of QoS policy is controlled by two level configurations. The first level is the system level to be the global control for the whole device. This object is for the system level. The second level is for each individual interface. The qosPrIfAdminPolicySource is for the interface level. So, the value of this object will decide that the value of qosPrIfAdminPolicySource can take precedence or not. If this object is configured to cops(3), the value of qosPrIfAdminPolicySource has the precedence configuration of the interface's provisioning of QoS policy source. That is to say if this object is configured to local(2), then the value of qosPrIfAdminPolicySource will be ignored. It means the provisioning of QoS policy source of all the interfaces in this device will be from local information if this MIB is configured to local(2). If this object is configured to cops(3), then the final provisioning of QoS policy of an interface is determined by the configuration of the qosPrIfAdminPolicySource object of that interface. Changing qosPrIfAdminPolicySource of an interface from cops(3) to local(2) while the value of this object is cops(3) makes the interface discard the QoS provisioning policy from the COPS server and uses the local QoS provisioning policy configuration instead.")
_QosPrOperPolicySource_Type = QosPolicySource
_QosPrOperPolicySource_Object = MibScalar
qosPrOperPolicySource = _QosPrOperPolicySource_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 159, 1, 1, 3),
    _QosPrOperPolicySource_Type()
)
qosPrOperPolicySource.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosPrOperPolicySource.setStatus("current")
if mibBuilder.loadTexts:
    qosPrOperPolicySource.setDescription("Indicates the operational source of a device's provisioning of QoS policy. Note that when qosPrAdminPolicySource transitions to cops(3), qosPrOperPolicySource will normally also transition to cops(3). In this situation, it is possible that qosPrOperPolicySource's transition will not occur immediately because the system is initializing the COPS function at the system booting up time, but rather after a small time lag to complete certain operations before going 'cops'.")


class _QosRsvpAdminPolicySource_Type(QosPolicySource):
    """Custom type qosRsvpAdminPolicySource based on QosPolicySource"""
    defaultValue = 2


_QosRsvpAdminPolicySource_Type.__name__ = "QosPolicySource"
_QosRsvpAdminPolicySource_Object = MibScalar
qosRsvpAdminPolicySource = _QosRsvpAdminPolicySource_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 159, 1, 1, 4),
    _QosRsvpAdminPolicySource_Type()
)
qosRsvpAdminPolicySource.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    qosRsvpAdminPolicySource.setStatus("current")
if mibBuilder.loadTexts:
    qosRsvpAdminPolicySource.setDescription("Indicates the desired source of a device's outsourcing of QoS policy. Outsourcing means the policy information is from outside source not from local information.")
_QosRsvpOperPolicySource_Type = QosPolicySource
_QosRsvpOperPolicySource_Object = MibScalar
qosRsvpOperPolicySource = _QosRsvpOperPolicySource_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 159, 1, 1, 5),
    _QosRsvpOperPolicySource_Type()
)
qosRsvpOperPolicySource.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosRsvpOperPolicySource.setStatus("current")
if mibBuilder.loadTexts:
    qosRsvpOperPolicySource.setDescription("Indicates the current operational source of a device's outsourcing of QoS policy. Note that when qosRsvpAdminPolicySource transitions to cops(3), qosRsvpOperPolicySource will normally also transition to cops(3). In this situation, it is possible that qosRsvpOperPolicySource's transition will not occur immediately because the system is initializing the COPS function at the system boot up time, but rather after a small time lag to complete certain operations before going 'cops'.")


class _QosCopsPolicyStatus_Type(Integer32):
    """Custom type qosCopsPolicyStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("keep", 1),
          ("discard", 2))
    )


_QosCopsPolicyStatus_Type.__name__ = "Integer32"
_QosCopsPolicyStatus_Object = MibScalar
qosCopsPolicyStatus = _QosCopsPolicyStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 159, 1, 1, 6),
    _QosCopsPolicyStatus_Type()
)
qosCopsPolicyStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    qosCopsPolicyStatus.setStatus("current")
if mibBuilder.loadTexts:
    qosCopsPolicyStatus.setDescription("This object indicates whether the QoS policy downloaded from COPS server should be kept or discarded by the system while the COPS function is not running in the system or the connection between PDP and PEP is lost or any other reason that system cannot get the QoS policy from COPS server.")
_QosPolicyInterfaceObjects_ObjectIdentity = ObjectIdentity
qosPolicyInterfaceObjects = _QosPolicyInterfaceObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 159, 1, 2)
)
_QosPrIfTable_Object = MibTable
qosPrIfTable = _QosPrIfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 159, 1, 2, 1)
)
if mibBuilder.loadTexts:
    qosPrIfTable.setStatus("current")
if mibBuilder.loadTexts:
    qosPrIfTable.setDescription("A list of interface entries. An entry will exist for each interface which can support the provisioning of QoS policy feature.")
_QosPrIfEntry_Object = MibTableRow
qosPrIfEntry = _QosPrIfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 159, 1, 2, 1, 1)
)
qosPrIfEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    qosPrIfEntry.setStatus("current")
if mibBuilder.loadTexts:
    qosPrIfEntry.setDescription("An entry containing the configuration of provisioning of QoS policy of a particular interface.")


class _QosPrIfAdminPolicySource_Type(QosPolicySource):
    """Custom type qosPrIfAdminPolicySource based on QosPolicySource"""
    defaultValue = 3


_QosPrIfAdminPolicySource_Type.__name__ = "QosPolicySource"
_QosPrIfAdminPolicySource_Object = MibTableColumn
qosPrIfAdminPolicySource = _QosPrIfAdminPolicySource_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 159, 1, 2, 1, 1, 1),
    _QosPrIfAdminPolicySource_Type()
)
qosPrIfAdminPolicySource.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    qosPrIfAdminPolicySource.setStatus("current")
if mibBuilder.loadTexts:
    qosPrIfAdminPolicySource.setDescription("Indicates the desired source of QoS provision policy for this interface. This object is only effective when the value of qosPrOperPolicySource is cops(3) and the value of qosEnabled is true(1).")
_QosPrIfOperPolicySource_Type = QosPolicySource
_QosPrIfOperPolicySource_Object = MibTableColumn
qosPrIfOperPolicySource = _QosPrIfOperPolicySource_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 159, 1, 2, 1, 1, 2),
    _QosPrIfOperPolicySource_Type()
)
qosPrIfOperPolicySource.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosPrIfOperPolicySource.setStatus("current")
if mibBuilder.loadTexts:
    qosPrIfOperPolicySource.setDescription("Indicates the operational source of QoS provisioning policy for this interface. When the value of the object qosPrOperPolicySource is local(2), the QoS provisioning policy for this interface is taken from device's local configuration. If qosPrOperPolicySource is configured to cops(3), the current operational source of QoS provisioning policy will depend on the configuration of qosPrIfAdminPolicySource object. Here is the logic. IF qosPrOperPolicySource == local(2) THEN qosPrIfOperPolicySource is local(2) ELSE IF qosPrOperPolicySource == cops(3) THEN IF qosPrIfAdminPolicySource == cops(3) THEN qosPrIfOperPolicySource is cops(3) ELSE qosPrIfOperPolicySource is local(2) ELSE qosPrIfOperPolicySource is none(1) END END For example, if qosPrOperPolicySource shows local(2), although the qosPrIfAdminPolicySource is configured cops(3), the QoS provisioning policy running on this interface is from local device configuration. It means this object will be local(2). Note that when qosPrIfAdminPolicySource transitions to cops(3) if qosPrOperPolicySource is cops(3), qosPrIfOperPolicySource will normally also transition to cops(3). In this situation, it is possible that qosPrIfOperPolicySource's transition will not occur immediately because the system is initializing the COPS function at the system boot up time, but rather after a small time lag to complete certain operations before going 'cops'.")
_QosIfCapabilityTable_Object = MibTable
qosIfCapabilityTable = _QosIfCapabilityTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 159, 1, 2, 2)
)
if mibBuilder.loadTexts:
    qosIfCapabilityTable.setStatus("current")
if mibBuilder.loadTexts:
    qosIfCapabilityTable.setDescription("A list of interface entries. An entry will exist for each interface which can support the QoS feature.")
_QosIfCapabilityEntry_Object = MibTableRow
qosIfCapabilityEntry = _QosIfCapabilityEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 159, 1, 2, 2, 1)
)
qosIfCapabilityEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-QOS-POLICY-CONFIG-MIB", "qosIfDirection"),
    (0, "CISCO-QOS-POLICY-CONFIG-MIB", "qosIfQType"),
)
if mibBuilder.loadTexts:
    qosIfCapabilityEntry.setStatus("current")
if mibBuilder.loadTexts:
    qosIfCapabilityEntry.setDescription("A description of an interface's QoS capabilities.")


class _QosIfDirection_Type(Integer32):
    """Custom type qosIfDirection based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("ingress", 1),
          ("egress", 2),
          ("both", 3))
    )


_QosIfDirection_Type.__name__ = "Integer32"
_QosIfDirection_Object = MibTableColumn
qosIfDirection = _QosIfDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 159, 1, 2, 2, 1, 1),
    _QosIfDirection_Type()
)
qosIfDirection.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    qosIfDirection.setStatus("current")
if mibBuilder.loadTexts:
    qosIfDirection.setDescription("The traffic direction of the interface. 'ingress' means the traffic coming in the interface. 'egress' means the traffic going out the interface. 'both' means the traffic coming in and going out.")
_QosIfQType_Type = QosInterfaceQueueType
_QosIfQType_Object = MibTableColumn
qosIfQType = _QosIfQType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 159, 1, 2, 2, 1, 2),
    _QosIfQType_Type()
)
qosIfQType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    qosIfQType.setStatus("current")
if mibBuilder.loadTexts:
    qosIfQType.setDescription("The interface type in terms of number of queues and thresholds. A queue is a buffer for storing network packets. A threshold is a water mark used to control traffic amount of a queue.")


class _QosIfCapabilities_Type(Bits):
    """Custom type qosIfCapabilities based on Bits"""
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

_QosIfCapabilities_Type.__name__ = "Bits"
_QosIfCapabilities_Object = MibTableColumn
qosIfCapabilities = _QosIfCapabilities_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 159, 1, 2, 2, 1, 3),
    _QosIfCapabilities_Type()
)
qosIfCapabilities.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qosIfCapabilities.setStatus("current")
if mibBuilder.loadTexts:
    qosIfCapabilities.setDescription("An enumeration of interface capabilities. Used by the management side to select policies and configuration to push to the device.")
_CiscoQosPolicyMIBNotifications_ObjectIdentity = ObjectIdentity
ciscoQosPolicyMIBNotifications = _CiscoQosPolicyMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 159, 2)
)
_CiscoQosPolicyConfigMIBConformance_ObjectIdentity = ObjectIdentity
ciscoQosPolicyConfigMIBConformance = _CiscoQosPolicyConfigMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 159, 3)
)
_CiscoQosPolicyConfigMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoQosPolicyConfigMIBCompliances = _CiscoQosPolicyConfigMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 159, 3, 1)
)
_CiscoQosPolicyConfigMIBGroups_ObjectIdentity = ObjectIdentity
ciscoQosPolicyConfigMIBGroups = _CiscoQosPolicyConfigMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 159, 3, 2)
)

# Managed Objects groups

qosGlobalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 159, 3, 2, 1)
)
qosGlobalGroup.setObjects(
    ("CISCO-QOS-POLICY-CONFIG-MIB", "qosEnabled")
)
if mibBuilder.loadTexts:
    qosGlobalGroup.setStatus("current")
if mibBuilder.loadTexts:
    qosGlobalGroup.setDescription("A collection of objects providing the ability to enable/disable QoS feature on the device.")

qosPrGlobalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 159, 3, 2, 2)
)
qosPrGlobalGroup.setObjects(
      *(("CISCO-QOS-POLICY-CONFIG-MIB", "qosPrAdminPolicySource"),
        ("CISCO-QOS-POLICY-CONFIG-MIB", "qosPrOperPolicySource"))
)
if mibBuilder.loadTexts:
    qosPrGlobalGroup.setStatus("current")
if mibBuilder.loadTexts:
    qosPrGlobalGroup.setDescription("A collection of objects providing the global configuration of the provisioning of QoS policy source on the device.")

qosRsvpGlobalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 159, 3, 2, 3)
)
qosRsvpGlobalGroup.setObjects(
      *(("CISCO-QOS-POLICY-CONFIG-MIB", "qosRsvpAdminPolicySource"),
        ("CISCO-QOS-POLICY-CONFIG-MIB", "qosRsvpOperPolicySource"))
)
if mibBuilder.loadTexts:
    qosRsvpGlobalGroup.setStatus("current")
if mibBuilder.loadTexts:
    qosRsvpGlobalGroup.setDescription("A collection of objects providing the global configuration of the outsourcing of QoS policy source on the device.")

qosPrInterfaceGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 159, 3, 2, 4)
)
qosPrInterfaceGroup.setObjects(
      *(("CISCO-QOS-POLICY-CONFIG-MIB", "qosPrIfAdminPolicySource"),
        ("CISCO-QOS-POLICY-CONFIG-MIB", "qosPrIfOperPolicySource"))
)
if mibBuilder.loadTexts:
    qosPrInterfaceGroup.setStatus("current")
if mibBuilder.loadTexts:
    qosPrInterfaceGroup.setDescription("A collection of objects providing the interface level configuration of the provisioning of QoS policy source on the device.")

qosInterfaceCapabilityGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 159, 3, 2, 5)
)
qosInterfaceCapabilityGroup.setObjects(
    ("CISCO-QOS-POLICY-CONFIG-MIB", "qosIfCapabilities")
)
if mibBuilder.loadTexts:
    qosInterfaceCapabilityGroup.setStatus("current")
if mibBuilder.loadTexts:
    qosInterfaceCapabilityGroup.setDescription("A collection of object providing the QoS capabilities of the interface on the device to help QoS policy configuration.")

qosCopsPolicyStatusGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 159, 3, 2, 6)
)
qosCopsPolicyStatusGroup.setObjects(
    ("CISCO-QOS-POLICY-CONFIG-MIB", "qosCopsPolicyStatus")
)
if mibBuilder.loadTexts:
    qosCopsPolicyStatusGroup.setStatus("current")
if mibBuilder.loadTexts:
    qosCopsPolicyStatusGroup.setDescription("A collection of object providing the status of QoS policy downloaded from COPS server.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoQosPolicyConfigMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 159, 3, 1, 1)
)
ciscoQosPolicyConfigMIBCompliance.setObjects(
      *(("CISCO-QOS-POLICY-CONFIG-MIB", "qosGlobalGroup"),
        ("CISCO-QOS-POLICY-CONFIG-MIB", "qosPrGlobalGroup"),
        ("CISCO-QOS-POLICY-CONFIG-MIB", "qosRsvpGlobalGroup"),
        ("CISCO-QOS-POLICY-CONFIG-MIB", "qosPrInterfaceGroup"),
        ("CISCO-QOS-POLICY-CONFIG-MIB", "qosInterfaceCapabilityGroup"),
        ("CISCO-QOS-POLICY-CONFIG-MIB", "qosCopsPolicyStatusGroup"))
)
if mibBuilder.loadTexts:
    ciscoQosPolicyConfigMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoQosPolicyConfigMIBCompliance.setDescription("The compliance statement for the CISCO-QOS-POLICY-CONFIG-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-QOS-POLICY-CONFIG-MIB",
    **{"QosPolicySource": QosPolicySource,
       "ciscoQosPolicyConfigMIB": ciscoQosPolicyConfigMIB,
       "ciscoQosPolicyConfigMIBObjects": ciscoQosPolicyConfigMIBObjects,
       "qosPolicyGlobalObjects": qosPolicyGlobalObjects,
       "qosEnabled": qosEnabled,
       "qosPrAdminPolicySource": qosPrAdminPolicySource,
       "qosPrOperPolicySource": qosPrOperPolicySource,
       "qosRsvpAdminPolicySource": qosRsvpAdminPolicySource,
       "qosRsvpOperPolicySource": qosRsvpOperPolicySource,
       "qosCopsPolicyStatus": qosCopsPolicyStatus,
       "qosPolicyInterfaceObjects": qosPolicyInterfaceObjects,
       "qosPrIfTable": qosPrIfTable,
       "qosPrIfEntry": qosPrIfEntry,
       "qosPrIfAdminPolicySource": qosPrIfAdminPolicySource,
       "qosPrIfOperPolicySource": qosPrIfOperPolicySource,
       "qosIfCapabilityTable": qosIfCapabilityTable,
       "qosIfCapabilityEntry": qosIfCapabilityEntry,
       "qosIfDirection": qosIfDirection,
       "qosIfQType": qosIfQType,
       "qosIfCapabilities": qosIfCapabilities,
       "ciscoQosPolicyMIBNotifications": ciscoQosPolicyMIBNotifications,
       "ciscoQosPolicyConfigMIBConformance": ciscoQosPolicyConfigMIBConformance,
       "ciscoQosPolicyConfigMIBCompliances": ciscoQosPolicyConfigMIBCompliances,
       "ciscoQosPolicyConfigMIBCompliance": ciscoQosPolicyConfigMIBCompliance,
       "ciscoQosPolicyConfigMIBGroups": ciscoQosPolicyConfigMIBGroups,
       "qosGlobalGroup": qosGlobalGroup,
       "qosPrGlobalGroup": qosPrGlobalGroup,
       "qosRsvpGlobalGroup": qosRsvpGlobalGroup,
       "qosPrInterfaceGroup": qosPrInterfaceGroup,
       "qosInterfaceCapabilityGroup": qosInterfaceCapabilityGroup,
       "qosCopsPolicyStatusGroup": qosCopsPolicyStatusGroup}
)
