# SNMP MIB module (CISCO-CABLE-QOS-MONITOR-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CABLE-QOS-MONITOR-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:08:00 2026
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

(DateAndTime,
 DisplayString,
 MacAddress,
 PhysAddress,
 RowStatus,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoCableQosMonitorMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 341)
)
if mibBuilder.loadTexts:
    ciscoCableQosMonitorMIB.setRevisions(
        ("2004-02-20 00:00",
         "2003-04-03 00:00",
         "2003-03-04 00:00")
    )
if mibBuilder.loadTexts:
    ciscoCableQosMonitorMIB.setLastUpdated("200402200000Z")
if mibBuilder.loadTexts:
    ciscoCableQosMonitorMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoCableQosMonitorMIB.setContactInfo(" Cisco Systems Customer Service Postal: Cisco Systems 170 West Tasman Drive San Jose, CA 95134 U.S.A. Phone: +1 800 553-NETS E-mail: cs-ubr@cisco.com")
if mibBuilder.loadTexts:
    ciscoCableQosMonitorMIB.setDescription("This is the MIB module for subscriber QoS monitoring for DOCSIS-compliant Cable Modem Termination Systems (CMTS). Several subscriber behavior can be monitored: 1. When the subscriber requests for more resources than as defined by its QoS parameter set. In this case, though requested for more rate-limiting happens in the CMTS, hence, the subscriber will get only as much resources as defined by its registered QoS parameter set. In this mib, QoS parameter set refers to QoS profiles for 1.0 modems and refer to service class names for 1.1 and 2.0 modems. 2. When the subscriber continuously utilizes the resources to the upper limit or very near to the upper limit as defined by its QoS parameter set. 3. When the subscriber sometimes or never utilizes the resources as defined by the upper limit of the QoS parameter set. In the first two cases, we need to monitor the subscribers as upstream/downstream is a shared medium, and if all subscribers start consuming resources as per their peak rate, or a percentage of it, CMTS will be hard pressed for resources. So, even though such subscribers are using resources within the limits as defined by their QoS parameter set, from the CMTS point of view, they are over consuming. Through out this MIB, we refer to this behavior of subscribers as over consumption of resources and such subscribers will be the violating subscribers. The subscriber QoS Monitoring is a software feature provided on the CMTS so that the CMTS may identify such subscribers who over consume resources based on their QoS parameter set, report them to a management entity, and automatically mitigate the problem where possible. This is done by penalizing the violating subscribers by changing their QoS parameter set to enforced QoS parameter set. The MIB allows to create enforce rules which are used to determine the over consumption of resources. The enforce rule contains monitoring and enforced QoS parameter set. The subscribers who over consume their bandwidth are flagged and NMS notified of all such violations. The MIB also provides a unified view of all over-consuming subscribers.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CCQMRuleDirection(TextualConvention, Integer32):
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
        *(("upstream", 1),
          ("downstream", 2),
          ("bidirection", 3))
    )

    if mibBuilder.loadTexts:
        description = "The CCQMRuleDirection is used to indicate the direction to which the enforce rule applies to. It has the following defined values: - 'upstream', is used for an enforce rule in the direction from subscriber to CMTS - 'downstream', is used for an enforce rule in the direction from CMTS to the subscriber. - 'bidirection', which can mean neither upstream or downstream but a combined enforce rule. "


# MIB Managed Objects in the order of their OIDs

_CiscoCableQosMonitorMIBObjects_ObjectIdentity = ObjectIdentity
ciscoCableQosMonitorMIBObjects = _CiscoCableQosMonitorMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 1)
)
_CcqmEnforceRuleObjects_ObjectIdentity = ObjectIdentity
ccqmEnforceRuleObjects = _CcqmEnforceRuleObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 1, 1)
)
_CcqmCmtsEnforceRuleTable_Object = MibTable
ccqmCmtsEnforceRuleTable = _CcqmCmtsEnforceRuleTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 1, 1, 1)
)
if mibBuilder.loadTexts:
    ccqmCmtsEnforceRuleTable.setStatus("current")
if mibBuilder.loadTexts:
    ccqmCmtsEnforceRuleTable.setDescription("This table contains the attributes of the QoS enforce rules present on the CMTS. These enforce rules define the criteria for identifying subscribers who over consume resources. This could be as simple as bytes transmitted over the last monitoring duration and checked at a rate equal to the sample rate. In the sliding window concept used, the monitoring duration is the size of the window. This window slides by an amount that is equal to the sample rate. At every sample rate the bytes transmitted in the time equal to a monitoring duration is checked. If this is found to be larger than the threshold limit which is calculated by multiplying the defined average rate by the monitoring duration per monitoring duration, the subscriber is flagged as over consuming. Else the monitoring will continue. For example let the monitoring duration be 360 minutes and sample rate be 30 minutes. If the average rate is 2kbits/sec then every 30 minutes we check if the bytes transmitted in the last 360 minutes exceeded 5.4Mbytes bytes. If so, the subscriber is over consuming. The enforce rule has a one to one mapping to QoS profiles in case of DOCSIS1.0 (and DOCSIS1.0+ modems) and to service class names in case of DOCSIS1.1 and DOCSIS2.0 modems. It defines the registered QoS parameter set and an enforced QoS parameter set be applied if found to be violating the registered QoS parameter set. The enforce rule also defines a penalty period for which the enforced QoS parameter set will be applied. The registered QoS parameter set will be restored when the penalty period expires. The monitoring can be of two types: 1) Legacy/Basic monitoring: There is only one threshold and one monitoring-duration and the monitoring-duration can be more than one day and within a day there is no distinction among hours as peak or offpeak hours. An example would be: monitoring duration : 2 days Average rate : 2kbits/sec 2) Peak-offPeak monitoring: A maximum of two peak durations can be defined with in a day and the remaining hours are treated as off-peak and the monitoring will happen during these offpeak hours if the offpeak duration and threhold are defined. The monitoring-duration and threshold for all three, first peak, second peak and offpeak can be different. Here, the monitoring duration for any of the peaks or offpeak cannot be more than a day. An example when both peaks and offpeak are defined is: First peak: monitoring duration: Between 6am to 9am i.e., 3hours Average rate : 2kbits/sec Second peak: monitoring duration: Between 6pm to 10pm i.e., 4hrs Average rate : 3kbits/sec Off peak: Remaining hours in the day i.e., 12 midnight to 6:00am, 9am to 6pm and 10pm to 12mignight. monitoring duration: 2 hours Average rate : 1kbits/sec.")
_CcqmCmtsEnforceRuleEntry_Object = MibTableRow
ccqmCmtsEnforceRuleEntry = _CcqmCmtsEnforceRuleEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 1, 1, 1, 1)
)
ccqmCmtsEnforceRuleEntry.setIndexNames(
    (0, "CISCO-CABLE-QOS-MONITOR-MIB", "ccqmCmtsEnfRuleName"),
)
if mibBuilder.loadTexts:
    ccqmCmtsEnforceRuleEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccqmCmtsEnforceRuleEntry.setDescription("A set of attributes of a enforce rule on the CMTS. One entry exists for each QoS enforce rule. It is indexed by ccqmCmtsEnfRuleName as each enforce rule is associated with a unique name. The user can define the legacy/basic monitoring as: Suppose, the duration is 2 hours and the average rate is 2kbits/sec, so the following object would be need to set: ccqmCmtsEnfRuleMonType = 1 (Basic) ccqmCmtsEnfRuleMonDuration = 120 (minutes) ccqmCmtsEnfRuleAvgRate = 2 (kbits/sec) Consider the example of setting the following peak-offpeak monitoring: First peak time: Morning 6:00am to 9:00am. Average rate is 2kbits/sec. Second peak time: Evening 6:00pm to 10:00pm. Average rate is 3kbits/sec. Offpeak time: The remaining time i.e., 12:00 midnight to 6:00am and from 9:00am to 6:00pm and 10:00pm to 12:00 midnight would constitute the offpeak time. Let us assume the monitoring-duration is 2 hours and the average rate is 1kbits/sec. And so the relevant objects would look like: ccqmCmtsEnfRuleMonType = 2 (peakOffPeak) ccqmCmtsEnfRuleFirstPeakTime = 6 (0600 hours) ccqmCmtsEnfRuleFirstDuration = 180 min (3 hours) ccqmCmtsEnfRuleFirstAvgRate = 2 (kbits/sec) ccqmCmtsEnfRuleSecondPeakTime = 18 (1800 hours) ccqmCmtsEnfRuleSecondDuration = 240 min (4 hours) ccqmCmtsEnfRuleSecondAvgRate = 3 (kbits/sec) ccqmCmtsEnfRuleOffPeakDuration = 160 min (2 hours) ccqmCmtsEnfRuleOffPeakAvgRate = 1 (kbits/sec).")


class _CcqmCmtsEnfRuleName_Type(DisplayString):
    """Custom type ccqmCmtsEnfRuleName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 15),
    )


_CcqmCmtsEnfRuleName_Type.__name__ = "DisplayString"
_CcqmCmtsEnfRuleName_Object = MibTableColumn
ccqmCmtsEnfRuleName = _CcqmCmtsEnfRuleName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 1, 1, 1, 1, 1),
    _CcqmCmtsEnfRuleName_Type()
)
ccqmCmtsEnfRuleName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleName.setStatus("current")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleName.setDescription("The name of the enforce rule.")


class _CcqmCmtsEnfRuleRegQoS_Type(Unsigned32):
    """Custom type ccqmCmtsEnfRuleRegQoS based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16383),
    )


_CcqmCmtsEnfRuleRegQoS_Type.__name__ = "Unsigned32"
_CcqmCmtsEnfRuleRegQoS_Object = MibTableColumn
ccqmCmtsEnfRuleRegQoS = _CcqmCmtsEnfRuleRegQoS_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 1, 1, 1, 1, 2),
    _CcqmCmtsEnfRuleRegQoS_Type()
)
ccqmCmtsEnfRuleRegQoS.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleRegQoS.setStatus("current")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleRegQoS.setReference("docsIfQosProfIndex from draft-ietf-ipcdn-docs-rfmibv2-05.txt")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleRegQoS.setDescription("This object represents a pointer to the object describing the quality of service attributes associated with the registered service of the subscriber. For DOCSIS1.0 (DOCSIS1.0+) subscribers it is the index in the docsIfQosProfileTable. If no associated entry in docsIfQosProfileTable exists, this object returns a value of zero. Similarly this object can be set to 0 to indicate no entry in the docsIfQosProfileTable associated with this QoS profile. This object is applicable for DOCSIS1.0 (and DOCSIS1.0+) modems and it can be set only when ccqmCmtsEnfRuleDocsVer is set to docsis10(2). This object cannot be changed when ccqmCmtsEnfRuleRowStatus is active(1).")


class _CcqmCmtsEnfRuleEnfQos_Type(Unsigned32):
    """Custom type ccqmCmtsEnfRuleEnfQos based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16383),
    )


_CcqmCmtsEnfRuleEnfQos_Type.__name__ = "Unsigned32"
_CcqmCmtsEnfRuleEnfQos_Object = MibTableColumn
ccqmCmtsEnfRuleEnfQos = _CcqmCmtsEnfRuleEnfQos_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 1, 1, 1, 1, 3),
    _CcqmCmtsEnfRuleEnfQos_Type()
)
ccqmCmtsEnfRuleEnfQos.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleEnfQos.setStatus("current")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleEnfQos.setReference("docsIfQosProfIndex from draft-ietf-ipcdn-docs-rfmibv2-05.txt")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleEnfQos.setDescription("This object represents a pointer to the object describing the quality of service attributes associated with the registered service of the subscriber. For DOCSIS1.0 (and DOCSIS1.0+) subscribers it is the index in the docsIfQosProfileTable. If no associated entry in docsIfQosProfileTable exists, this object returns a value of zero. Similarly this object can be set to 0 to indicate no entry in the docsIfQosProfileTable associated with this QoS profile. This object is applicable for DOCSIS1.0 (and DOCSIS1.0+) modems and it can be set only when ccqmCmtsEnfRuleDocsVer is set to docsis10(2). This object cannot be changed when ccqmCmtsEnfRuleRowStatus is active(1).")


class _CcqmCmtsEnfRuleMonDuration_Type(Unsigned32):
    """Custom type ccqmCmtsEnfRuleMonDuration based on Unsigned32"""
    defaultValue = 360

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(10, 44640),
    )


_CcqmCmtsEnfRuleMonDuration_Type.__name__ = "Unsigned32"
_CcqmCmtsEnfRuleMonDuration_Object = MibTableColumn
ccqmCmtsEnfRuleMonDuration = _CcqmCmtsEnfRuleMonDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 1, 1, 1, 1, 4),
    _CcqmCmtsEnfRuleMonDuration_Type()
)
ccqmCmtsEnfRuleMonDuration.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleMonDuration.setStatus("current")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleMonDuration.setUnits("minutes")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleMonDuration.setDescription("This object represents the duration for which subscribers would be monitored to determine if they were over consuming resources. This object can be set only when ccqmCmtsEnfRuleMonType is set to basic(1). If peak-offpeak monitoring is enabled i.e., ccqmCmtsEnfRuleMonType and is set to peakOffPeak (2) this object when polled would return the duration value valid at that time of the day and 0 if no monitoring is taking place at that time. Both ccqmCmtsEnfRuleMonDuration and ccqmCmtsEnfRuleAvgRate need to be set before legacy/basic monitoring can be started. This object cannot be changed when ccqmCmtsEnfRuleRowStatus is active(1).")
_CcqmCmtsEnfRuleSampleRate_Type = Unsigned32
_CcqmCmtsEnfRuleSampleRate_Object = MibTableColumn
ccqmCmtsEnfRuleSampleRate = _CcqmCmtsEnfRuleSampleRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 1, 1, 1, 1, 5),
    _CcqmCmtsEnfRuleSampleRate_Type()
)
ccqmCmtsEnfRuleSampleRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleSampleRate.setStatus("current")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleSampleRate.setUnits("minutes")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleSampleRate.setDescription("This object represents the interval at which a decision would be made to check if the subscriber over consumed his resources based on the subscriber usage in the past duration. Since the duration can range between 10 minutes to 30 days hence the range of sample rate would change accordingly too. Some empirical calculations for the same are: The maximum memory to be used per line card for STM is 10 MBytes. The maximum number of modems that can be supported is 6000 per line card. Now, per sample memory consumption is 8 bytes hence approximately, the maximum number of samples that can be allowed are 10 * 10 ^ 6 / (6 * 10 ^ 3 * 2 * 8) ~ 100 Hence, given the duration the sample rate would be calculated as duration / 100 = sample rate only if the duration happens to be more than 1440. For cases when the duration is less than 1440, the sample rate range would be between 10 to 30. This object cannot be changed when ccqmCmtsEnfRuleRowStatus is active(1).")


class _CcqmCmtsEnfRulePenaltyPeriod_Type(Unsigned32):
    """Custom type ccqmCmtsEnfRulePenaltyPeriod based on Unsigned32"""
    defaultValue = 10080

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10080),
    )


_CcqmCmtsEnfRulePenaltyPeriod_Type.__name__ = "Unsigned32"
_CcqmCmtsEnfRulePenaltyPeriod_Object = MibTableColumn
ccqmCmtsEnfRulePenaltyPeriod = _CcqmCmtsEnfRulePenaltyPeriod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 1, 1, 1, 1, 6),
    _CcqmCmtsEnfRulePenaltyPeriod_Type()
)
ccqmCmtsEnfRulePenaltyPeriod.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRulePenaltyPeriod.setStatus("current")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRulePenaltyPeriod.setUnits("minutes")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRulePenaltyPeriod.setDescription("This object represents the period in which the enforced QoS parameter set will be in effect from the time of detection. When the time as defined by this object expires, the registered QoS parameter set would be restored. This object cannot be changed when ccqmCmtsEnfRuleRowStatus is active(1).")
_CcqmCmtsEnfRuleByteCount_Type = Unsigned32
_CcqmCmtsEnfRuleByteCount_Object = MibTableColumn
ccqmCmtsEnfRuleByteCount = _CcqmCmtsEnfRuleByteCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 1, 1, 1, 1, 7),
    _CcqmCmtsEnfRuleByteCount_Type()
)
ccqmCmtsEnfRuleByteCount.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleByteCount.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleByteCount.setUnits("1000 bytes")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleByteCount.setDescription("The number of kbytes that the subscriber can transmit in the monitoring duration as indicated by ccqmCmtsEnfRuleMonDuration before being flagged as over consuming. This object cannot be changed when ccqmCmtsEnfRuleRowStatus is active(1).")
_CcqmCmtsEnfRuleDirection_Type = CCQMRuleDirection
_CcqmCmtsEnfRuleDirection_Object = MibTableColumn
ccqmCmtsEnfRuleDirection = _CcqmCmtsEnfRuleDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 1, 1, 1, 1, 8),
    _CcqmCmtsEnfRuleDirection_Type()
)
ccqmCmtsEnfRuleDirection.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleDirection.setStatus("current")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleDirection.setDescription("Specifies if the average rate specified by ccqmCmtsEnfRuleAvgRate is for the upstream/downstream direction. Setting to bidirection(3) is not permitted. This object cannot be changed when ccqmCmtsEnfRuleRowStatus is active(1).")


class _CcqmCmtsEnfRuleAutoEnforce_Type(TruthValue):
    """Custom type ccqmCmtsEnfRuleAutoEnforce based on TruthValue"""
    defaultValue = 2


_CcqmCmtsEnfRuleAutoEnforce_Type.__name__ = "TruthValue"
_CcqmCmtsEnfRuleAutoEnforce_Object = MibTableColumn
ccqmCmtsEnfRuleAutoEnforce = _CcqmCmtsEnfRuleAutoEnforce_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 1, 1, 1, 1, 9),
    _CcqmCmtsEnfRuleAutoEnforce_Type()
)
ccqmCmtsEnfRuleAutoEnforce.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleAutoEnforce.setStatus("current")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleAutoEnforce.setDescription("If the ccqmCmtsEnfRuleAutoEnforce is TRUE, the enforced QoS parameter set as specified by ccqmCmtsEnfRuleEnfQos for DOCSIS1.0 (and DOCSIS1.0+) modems or ccqmCmtsEnfRuleEnfSerClassName for DOCSIS1.1 and DOCSIS2.0 modems will be automatically enforced when an over consuming subscriber is detected. Otherwise the change should be done manually. This object cannot be changed when ccqmCmtsEnfRuleRowStatus is active(1).")
_CcqmCmtsEnfRuleRowStatus_Type = RowStatus
_CcqmCmtsEnfRuleRowStatus_Object = MibTableColumn
ccqmCmtsEnfRuleRowStatus = _CcqmCmtsEnfRuleRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 1, 1, 1, 1, 10),
    _CcqmCmtsEnfRuleRowStatus_Type()
)
ccqmCmtsEnfRuleRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleRowStatus.setDescription("The object controls and reflects the status of rows in this table. All row status values are supported. The status of the row needs to be changed from active(1) to notInService(2) in cases when any of the enforce rule objects need to be changed. If there is any monitoring associated with this enforce rule ongoing at this time, it as well as all the statistics collected over the sample rate and monitoring duration will be cleared when the row status is changed from active(1) to notInService(2). The monitoring will start again only when the row status is changed to active(1).")
_CcqmCmtsEnfRuleAvgRate_Type = Unsigned32
_CcqmCmtsEnfRuleAvgRate_Object = MibTableColumn
ccqmCmtsEnfRuleAvgRate = _CcqmCmtsEnfRuleAvgRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 1, 1, 1, 1, 11),
    _CcqmCmtsEnfRuleAvgRate_Type()
)
ccqmCmtsEnfRuleAvgRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleAvgRate.setStatus("current")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleAvgRate.setUnits("kbits/sec")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleAvgRate.setDescription("This object defines the rate at which the subscriber is allowed to consume for the monitoring duration. So, if this rate is defined to be 2kbits/sec and the monitoring duration is set to be 120 minutes, then every sample period the subscribers consumption in the last monitoring duration would be compared against 1.8Mbytes. This object can be set only when ccqmCmtsEnfRuleMonType is set to basic(1) else when polled it will return the rate valid at that time of the day and 0 if no monitoring is taking place at that time.")


class _CcqmCmtsEnfRuleDocsVer_Type(Integer32):
    """Custom type ccqmCmtsEnfRuleDocsVer based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("others", 1),
          ("docsis10", 2))
    )


_CcqmCmtsEnfRuleDocsVer_Type.__name__ = "Integer32"
_CcqmCmtsEnfRuleDocsVer_Object = MibTableColumn
ccqmCmtsEnfRuleDocsVer = _CcqmCmtsEnfRuleDocsVer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 1, 1, 1, 1, 12),
    _CcqmCmtsEnfRuleDocsVer_Type()
)
ccqmCmtsEnfRuleDocsVer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleDocsVer.setStatus("current")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleDocsVer.setDescription("This defines the DOCSIS version of the modems that the enforce rule would be applicable to. If it is set to docsis10(2) then only ccqmCmtsEnfRuleRegQoS and ccqmCmtsEnfRuleEnfQoS can be set and if previously ccqmCmtsEnfRuleRegSerClassName and ccqmCmtsEnfRuleEnfSerClassName were set, they will be reset to NULL and if it set to others(1) then only ccqmCmtsEnfRuleRegSerClassName and ccqmCmtsEnfRuleEnfSerClassName can be set and if previously ccqmCmtsEnfRuleRegQoS and ccqmCmtsEnfRuleEnfQoS were set they will be reset to 0.")


class _CcqmCmtsEnfRuleRegSerClassName_Type(DisplayString):
    """Custom type ccqmCmtsEnfRuleRegSerClassName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 16),
    )


_CcqmCmtsEnfRuleRegSerClassName_Type.__name__ = "DisplayString"
_CcqmCmtsEnfRuleRegSerClassName_Object = MibTableColumn
ccqmCmtsEnfRuleRegSerClassName = _CcqmCmtsEnfRuleRegSerClassName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 1, 1, 1, 1, 13),
    _CcqmCmtsEnfRuleRegSerClassName_Type()
)
ccqmCmtsEnfRuleRegSerClassName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleRegSerClassName.setStatus("current")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleRegSerClassName.setDescription("This object represents a pointer to the object describing the quality of service attributes associated with the registered service of the subscriber. For DOCSIS1.1 and DOCSIS2.0 subscribers it is same as docsQosParamSetServiceClassName in docsQosParamSetTable. This object is applicable for DOCSIS1.1 and DOCSIS2.0 modems and it can be set only when ccqmCmtsEnfRuleDocsVer is set to others(1). This object cannot be changed when ccqmCmtsEnfRuleRowStatus is active(1).")


class _CcqmCmtsEnfRuleEnfSerClassName_Type(DisplayString):
    """Custom type ccqmCmtsEnfRuleEnfSerClassName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 16),
    )


_CcqmCmtsEnfRuleEnfSerClassName_Type.__name__ = "DisplayString"
_CcqmCmtsEnfRuleEnfSerClassName_Object = MibTableColumn
ccqmCmtsEnfRuleEnfSerClassName = _CcqmCmtsEnfRuleEnfSerClassName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 1, 1, 1, 1, 14),
    _CcqmCmtsEnfRuleEnfSerClassName_Type()
)
ccqmCmtsEnfRuleEnfSerClassName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleEnfSerClassName.setStatus("current")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleEnfSerClassName.setDescription("This object represents a pointer to the object describing the quality of service attributes associated with the registered service of the subscriber. For DOCSIS1.1 and DOCSIS2.0 subscribers it is same as docsQosParamSetServiceClassName in docsQosParamSetTable. This object is applicable only for DOCSIS1.1 modems and DOCSIS2.0 and it can be set only when ccqmCmtsEnfRuleDocsVer is set to others(1). This object cannot be changed when ccqmCmtsEnfRuleRowStatus is active(1).")


class _CcqmCmtsEnfRuleMonType_Type(Integer32):
    """Custom type ccqmCmtsEnfRuleMonType based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("basic", 1),
          ("peakOffPeak", 2))
    )


_CcqmCmtsEnfRuleMonType_Type.__name__ = "Integer32"
_CcqmCmtsEnfRuleMonType_Object = MibTableColumn
ccqmCmtsEnfRuleMonType = _CcqmCmtsEnfRuleMonType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 1, 1, 1, 1, 15),
    _CcqmCmtsEnfRuleMonType_Type()
)
ccqmCmtsEnfRuleMonType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleMonType.setStatus("current")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleMonType.setDescription("This object defines the monitoring type. If it is set to basic(1), then ccqmCmtsEnfRuleMonDuration and ccqmCmtsEnfRuleAvgRate are used to define the monitoring and if the peak-offpeak objects were set before, they will all be reset to 0 and if the user sets this object to peakOffPeak(2) the peak-offpeak objects are used to define the monitoring and ccqmCmtsEnfRuleMonDuration and ccqmCmtsEnfRuleAvgRate, if set before, will be reset to 0.")


class _CcqmCmtsEnfRuleFirstPeakTime_Type(Unsigned32):
    """Custom type ccqmCmtsEnfRuleFirstPeakTime based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 23),
    )


_CcqmCmtsEnfRuleFirstPeakTime_Type.__name__ = "Unsigned32"
_CcqmCmtsEnfRuleFirstPeakTime_Object = MibTableColumn
ccqmCmtsEnfRuleFirstPeakTime = _CcqmCmtsEnfRuleFirstPeakTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 1, 1, 1, 1, 16),
    _CcqmCmtsEnfRuleFirstPeakTime_Type()
)
ccqmCmtsEnfRuleFirstPeakTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleFirstPeakTime.setStatus("current")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleFirstPeakTime.setDescription("The user can define two peak times and the remaining hours will be treated as offpeak and the monitoring will happen for these offpeak hours if ccqmCmtsEnfRuleOffPeakDuration and ccqmCmtsEnfRuleOffPeakAvgRate are defined. The first peak parameters are defined using ccqmCmtsEnfRuleFirstPeakTime, ccqmCmtsEnfRuleFirstDuration and ccqmCmtsEnfRuleFirstAvgRate objects while the second peak parameters can be defined using ccqmCmtsEnfRuleSecondPeakTime, ccqmCmtsEnfRuleSecondDuration and ccqmCmtsEnfRuleSecondAvgRate. Each peak time has an associated average rate and a duration for which that average rate holds good. Defining the first peak is mandatory, though defining the second peak and offpeak is not mandatory. Both these peak times should be defined such that they don't overlap and the first peak time has to be an earlier time than the second peak time. User would need to use 24 hour clock for setting this. This object cannot be changed when ccqmCmtsEnfRuleRowStatus is active(1).")


class _CcqmCmtsEnfRuleFirstDuration_Type(Unsigned32):
    """Custom type ccqmCmtsEnfRuleFirstDuration based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(60, 1440),
    )


_CcqmCmtsEnfRuleFirstDuration_Type.__name__ = "Unsigned32"
_CcqmCmtsEnfRuleFirstDuration_Object = MibTableColumn
ccqmCmtsEnfRuleFirstDuration = _CcqmCmtsEnfRuleFirstDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 1, 1, 1, 1, 17),
    _CcqmCmtsEnfRuleFirstDuration_Type()
)
ccqmCmtsEnfRuleFirstDuration.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleFirstDuration.setStatus("current")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleFirstDuration.setUnits("minutes")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleFirstDuration.setDescription("This object defines the duration for which the first peak time would be applicable. When ccqmCmtsEnfRuleMonDuration is polled during first peak, it will return this value. The ccqmCmtsEnfRuleFirstPeakTime has to be defined before defining this object else it will be taken to start from 0. This object cannot be changed when ccqmCmtsEnfRuleRowStatus is active(1).")
_CcqmCmtsEnfRuleFirstAvgRate_Type = Unsigned32
_CcqmCmtsEnfRuleFirstAvgRate_Object = MibTableColumn
ccqmCmtsEnfRuleFirstAvgRate = _CcqmCmtsEnfRuleFirstAvgRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 1, 1, 1, 1, 18),
    _CcqmCmtsEnfRuleFirstAvgRate_Type()
)
ccqmCmtsEnfRuleFirstAvgRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleFirstAvgRate.setStatus("current")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleFirstAvgRate.setUnits("kbits/sec")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleFirstAvgRate.setDescription("This object defines the rate at which the subscriber is allowed to consume during the first peak duration. The ccqmCmtsEnfRuleFirstDuration has to be defined before defining this value. This object cannot be changed when ccqmCmtsEnfRuleRowStatus is active(1).")


class _CcqmCmtsEnfRuleSecondPeakTime_Type(Unsigned32):
    """Custom type ccqmCmtsEnfRuleSecondPeakTime based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 23),
    )


_CcqmCmtsEnfRuleSecondPeakTime_Type.__name__ = "Unsigned32"
_CcqmCmtsEnfRuleSecondPeakTime_Object = MibTableColumn
ccqmCmtsEnfRuleSecondPeakTime = _CcqmCmtsEnfRuleSecondPeakTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 1, 1, 1, 1, 19),
    _CcqmCmtsEnfRuleSecondPeakTime_Type()
)
ccqmCmtsEnfRuleSecondPeakTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleSecondPeakTime.setStatus("current")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleSecondPeakTime.setDescription("The user can define two peak times in a day. The second peak is defined using ccqmCmtsEnfRuleSecondPeakTime, ccqmCmtsEnfRuleSecondDuration and ccqmCmtsEnfRuleSecondThreshold objects while the first peak is defined using ccqmCmtsEnfRuleFirstPeakTime, ccqmCmtsEnfRuleFirstDuration and ccqmCmtsEnfRuleFirstDuration. For the remaining hours in the day, the off-peak monitoring would happen if both ccqmCmtsEnfRuleOffPeakDuration and ccqmCmtsEnfRuleOffPeakThreshold are defined. Defining the first peak is mandatory, though defining the second peak and offpeak is not mandatory. Both these peak times should be defined such that they don't overlap and the first peak time has to be an earlier time than the second peak time. ccqmCmtsEnfRuleSecondDuration can be set to 0 to indicate that the second peak monitoring no longer needs to be performed. The first peak has to be defined before defining the second peak time. User would need to use 24 hour clock for setting this. This object cannot be changed when ccqmCmtsEnfRuleRowStatus is active(1).")


class _CcqmCmtsEnfRuleSecondDuration_Type(Unsigned32):
    """Custom type ccqmCmtsEnfRuleSecondDuration based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1380),
    )


_CcqmCmtsEnfRuleSecondDuration_Type.__name__ = "Unsigned32"
_CcqmCmtsEnfRuleSecondDuration_Object = MibTableColumn
ccqmCmtsEnfRuleSecondDuration = _CcqmCmtsEnfRuleSecondDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 1, 1, 1, 1, 20),
    _CcqmCmtsEnfRuleSecondDuration_Type()
)
ccqmCmtsEnfRuleSecondDuration.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleSecondDuration.setStatus("current")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleSecondDuration.setUnits("minutes")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleSecondDuration.setDescription("This object defines the duration for which the second peak time would be applicable. When ccqmCmtsEnfRuleMonDuration is polled during second peak, it will return this value. It can be set to 0 to indicate that the second peak monitoring no longer needs to be performed. The ccqmCmtsEnfRuleSecondPeakTime has to be defined before defining this object. This object cannot be changed when ccqmCmtsEnfRuleRowStatus is active(1).")
_CcqmCmtsEnfRuleSecondAvgRate_Type = Unsigned32
_CcqmCmtsEnfRuleSecondAvgRate_Object = MibTableColumn
ccqmCmtsEnfRuleSecondAvgRate = _CcqmCmtsEnfRuleSecondAvgRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 1, 1, 1, 1, 21),
    _CcqmCmtsEnfRuleSecondAvgRate_Type()
)
ccqmCmtsEnfRuleSecondAvgRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleSecondAvgRate.setStatus("current")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleSecondAvgRate.setUnits("kbits/sec")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleSecondAvgRate.setDescription("This object defines the rate at which the subscriber is allowed to consume during the second peak duration. The ccqmCmtsEnfRuleSecondDuration has to be defined before defining this value. This object cannot be changed when ccqmCmtsEnfRuleRowStatus is active(1).")


class _CcqmCmtsEnfRuleOffPeakDuration_Type(Unsigned32):
    """Custom type ccqmCmtsEnfRuleOffPeakDuration based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1380),
    )


_CcqmCmtsEnfRuleOffPeakDuration_Type.__name__ = "Unsigned32"
_CcqmCmtsEnfRuleOffPeakDuration_Object = MibTableColumn
ccqmCmtsEnfRuleOffPeakDuration = _CcqmCmtsEnfRuleOffPeakDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 1, 1, 1, 1, 22),
    _CcqmCmtsEnfRuleOffPeakDuration_Type()
)
ccqmCmtsEnfRuleOffPeakDuration.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleOffPeakDuration.setStatus("current")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleOffPeakDuration.setUnits("minutes")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleOffPeakDuration.setDescription("This object defines the monitoring-duration that would be applicable for the offpeak times of the day. The off peak times are the times during the day when none of the first peak and second peak times are defined. If this object is set, when ccqmCmtsEnfRuleMonDuration is polled during offpeak times, it would return this value. Since only defining the first peak is mandatory, and defining second peak and off peak are optional the monitoring combinations during the day could be: 1) Only first peak 2) First peak and second peak 3) First peak and off peak 4) All three i.e., first peak, second peak and off peak. It can be set to 0 to indicate that the offpeak monitoring no longer needs to be performed. The first peak parameters have to be defined before defining this object. This object cannot be changed when ccqmCmtsEnfRuleRowStatus is active(1).")
_CcqmCmtsEnfRuleOffPeakAvgRate_Type = Unsigned32
_CcqmCmtsEnfRuleOffPeakAvgRate_Object = MibTableColumn
ccqmCmtsEnfRuleOffPeakAvgRate = _CcqmCmtsEnfRuleOffPeakAvgRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 1, 1, 1, 1, 23),
    _CcqmCmtsEnfRuleOffPeakAvgRate_Type()
)
ccqmCmtsEnfRuleOffPeakAvgRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleOffPeakAvgRate.setStatus("current")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleOffPeakAvgRate.setUnits("kbits/sec")
if mibBuilder.loadTexts:
    ccqmCmtsEnfRuleOffPeakAvgRate.setDescription("This object defines the rate at which the subscriber is allowed to consume during the off-peak duration. The ccqmCmtsEnfRuleOffPeakDuration has to be defined before defining this value. This object cannot be changed when ccqmCmtsEnfRuleRowStatus is active(1).")
_CcqmRuleViolateObjects_ObjectIdentity = ObjectIdentity
ccqmRuleViolateObjects = _CcqmRuleViolateObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 1, 2)
)
_CcqmEnfRuleViolateTable_Object = MibTable
ccqmEnfRuleViolateTable = _CcqmEnfRuleViolateTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 1, 2, 2)
)
if mibBuilder.loadTexts:
    ccqmEnfRuleViolateTable.setStatus("current")
if mibBuilder.loadTexts:
    ccqmEnfRuleViolateTable.setDescription("This table contains information of the subscribers who violated their enforce rule over the monitoring duration. In the sliding window concept used, the monitoring duration is the size of the window. This window slides by an amount that is equal to the sample rate. At every sample rate the bytes transmitted in the time equal to a monitoring duration is checked. If this is found to be larger than the defined byte count limit per monitoring duration, the subscriber is flagged as over consuming or to have violated his enforce rule. This table has entries for each of these violating subscribers. In case the violating subscriber has a enforced QoS parameter set, the QoS parameter set for such subscribers will be changed to the enforced QoS parameter set for the penalty time. When the penalty time expires, the subscriber gets his registered QoS parameter set restored and will no longer appear in this table but will be monitored. ")
_CcqmEnfRuleViolateEntry_Object = MibTableRow
ccqmEnfRuleViolateEntry = _CcqmEnfRuleViolateEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 1, 2, 2, 1)
)
ccqmEnfRuleViolateEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-CABLE-QOS-MONITOR-MIB", "ccqmEnfRuleViolateID"),
)
if mibBuilder.loadTexts:
    ccqmEnfRuleViolateEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccqmEnfRuleViolateEntry.setDescription("A set of attributes of a subscriber who violated his enforce rule in the monitoring period. An entry in this table exists for each subscriber who over-consumed resources based on his configured QoS parameter set. However those subscribers who have an enforced QoS parameter set associated with their enforce rule, will be removed from this table once their penalty time expires. An entry in this table can exist for ifEntry with an ifType of docsCableMaclayer(127).")
_CcqmEnfRuleViolateID_Type = Unsigned32
_CcqmEnfRuleViolateID_Object = MibTableColumn
ccqmEnfRuleViolateID = _CcqmEnfRuleViolateID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 1, 2, 2, 1, 1),
    _CcqmEnfRuleViolateID_Type()
)
ccqmEnfRuleViolateID.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccqmEnfRuleViolateID.setStatus("current")
if mibBuilder.loadTexts:
    ccqmEnfRuleViolateID.setDescription("An index assigned to the service flow by the CMTS. This represents an internal service flow ID.")
_CcqmEnfRuleViolateMacAddr_Type = MacAddress
_CcqmEnfRuleViolateMacAddr_Object = MibTableColumn
ccqmEnfRuleViolateMacAddr = _CcqmEnfRuleViolateMacAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 1, 2, 2, 1, 2),
    _CcqmEnfRuleViolateMacAddr_Type()
)
ccqmEnfRuleViolateMacAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccqmEnfRuleViolateMacAddr.setStatus("current")
if mibBuilder.loadTexts:
    ccqmEnfRuleViolateMacAddr.setDescription("MAC address of this subscriber. If the subscriber has multiple MAC addresses, this is the MAC address associated with the Cable interface.")


class _CcqmEnfRuleViolateRuleName_Type(DisplayString):
    """Custom type ccqmEnfRuleViolateRuleName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 15),
    )


_CcqmEnfRuleViolateRuleName_Type.__name__ = "DisplayString"
_CcqmEnfRuleViolateRuleName_Object = MibTableColumn
ccqmEnfRuleViolateRuleName = _CcqmEnfRuleViolateRuleName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 1, 2, 2, 1, 3),
    _CcqmEnfRuleViolateRuleName_Type()
)
ccqmEnfRuleViolateRuleName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccqmEnfRuleViolateRuleName.setStatus("current")
if mibBuilder.loadTexts:
    ccqmEnfRuleViolateRuleName.setDescription("A pointer to the enforce rule associated with this subscriber. It provides for referencing the enforce rule to determine the QoS monitoring parameters. This is same as ccqmCmtsEnfRuleName for the corresponding enforce rule in ccqmCmtsEnforceRuleTable.")
_CcqmEnfRuleViolateByteCount_Type = Unsigned32
_CcqmEnfRuleViolateByteCount_Object = MibTableColumn
ccqmEnfRuleViolateByteCount = _CcqmEnfRuleViolateByteCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 1, 2, 2, 1, 4),
    _CcqmEnfRuleViolateByteCount_Type()
)
ccqmEnfRuleViolateByteCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccqmEnfRuleViolateByteCount.setStatus("current")
if mibBuilder.loadTexts:
    ccqmEnfRuleViolateByteCount.setUnits("kbytes")
if mibBuilder.loadTexts:
    ccqmEnfRuleViolateByteCount.setDescription("The total kbytes consumed by the subscriber in the monitoring duration as specified in the corresponding enforce rule object ccqmCmtsEnfRuleMonDuration. If the monitoring is restarted due to change in enforce rule or any other circumstance this count will be reset.")
_CcqmEnfRuleViolateLastDetectTime_Type = DateAndTime
_CcqmEnfRuleViolateLastDetectTime_Object = MibTableColumn
ccqmEnfRuleViolateLastDetectTime = _CcqmEnfRuleViolateLastDetectTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 1, 2, 2, 1, 5),
    _CcqmEnfRuleViolateLastDetectTime_Type()
)
ccqmEnfRuleViolateLastDetectTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccqmEnfRuleViolateLastDetectTime.setStatus("current")
if mibBuilder.loadTexts:
    ccqmEnfRuleViolateLastDetectTime.setDescription("The time at which the subscriber was found to have violated his enforce rule and the time from which the enforced QoS parameter set, if any, was in effect. ")
_CcqmEnfRuleViolatePenaltyExpTime_Type = DateAndTime
_CcqmEnfRuleViolatePenaltyExpTime_Object = MibTableColumn
ccqmEnfRuleViolatePenaltyExpTime = _CcqmEnfRuleViolatePenaltyExpTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 1, 2, 2, 1, 6),
    _CcqmEnfRuleViolatePenaltyExpTime_Type()
)
ccqmEnfRuleViolatePenaltyExpTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccqmEnfRuleViolatePenaltyExpTime.setStatus("current")
if mibBuilder.loadTexts:
    ccqmEnfRuleViolatePenaltyExpTime.setDescription("The time when the original QoS parameter set will be restored for this violating subscriber. If there was no enforced QoS parameter set configured for this subscriber this object returns 0.")


class _CcqmEnfRuleViolateNotifEnable_Type(TruthValue):
    """Custom type ccqmEnfRuleViolateNotifEnable based on TruthValue"""
    defaultValue = 2


_CcqmEnfRuleViolateNotifEnable_Type.__name__ = "TruthValue"
_CcqmEnfRuleViolateNotifEnable_Object = MibScalar
ccqmEnfRuleViolateNotifEnable = _CcqmEnfRuleViolateNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 1, 2, 3),
    _CcqmEnfRuleViolateNotifEnable_Type()
)
ccqmEnfRuleViolateNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccqmEnfRuleViolateNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    ccqmEnfRuleViolateNotifEnable.setDescription("An indication of whether the ccqmEnfRuleViolateNotification is enabled or disabled.")
_CcqmRuleIfBwUtilObjects_ObjectIdentity = ObjectIdentity
ccqmRuleIfBwUtilObjects = _CcqmRuleIfBwUtilObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 1, 3)
)
_CcqmCmtsIfBwUtilTable_Object = MibTable
ccqmCmtsIfBwUtilTable = _CcqmCmtsIfBwUtilTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 1, 3, 1)
)
if mibBuilder.loadTexts:
    ccqmCmtsIfBwUtilTable.setStatus("current")
if mibBuilder.loadTexts:
    ccqmCmtsIfBwUtilTable.setDescription("This table contains the attributes which define the bandwidth utilization thresholds for the upstream and downstream interfaces and when the load on these interfaces exceeds the upper threshold, the monitoring of the associated modems service flows starts, and it stops when the interface utilization drops below the lower threshold. For the monitoring to start, there should be appropriate enforce-rules defined. In case no thresholds are defined, by default the monitoring of modems would take place if the appropriate enforce-rules are present.")
_CcqmCmtsIfBwUtilEntry_Object = MibTableRow
ccqmCmtsIfBwUtilEntry = _CcqmCmtsIfBwUtilEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 1, 3, 1, 1)
)
ccqmCmtsIfBwUtilEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    ccqmCmtsIfBwUtilEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccqmCmtsIfBwUtilEntry.setDescription("A set of attributes to provide additional level of control for monitoring modems. It is indexed by the ifIndex of upstream/downstream interface, thus, only docsCableDownstreamInterface(128) and docsCableUpstreamInterface(129) are allowed to be configured.")


class _CcqmCmtsIfBwUtilUpThreshold_Type(Unsigned32):
    """Custom type ccqmCmtsIfBwUtilUpThreshold based on Unsigned32"""
    defaultValue = 80

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 99),
    )


_CcqmCmtsIfBwUtilUpThreshold_Type.__name__ = "Unsigned32"
_CcqmCmtsIfBwUtilUpThreshold_Object = MibTableColumn
ccqmCmtsIfBwUtilUpThreshold = _CcqmCmtsIfBwUtilUpThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 1, 3, 1, 1, 1),
    _CcqmCmtsIfBwUtilUpThreshold_Type()
)
ccqmCmtsIfBwUtilUpThreshold.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccqmCmtsIfBwUtilUpThreshold.setStatus("current")
if mibBuilder.loadTexts:
    ccqmCmtsIfBwUtilUpThreshold.setUnits("percent")
if mibBuilder.loadTexts:
    ccqmCmtsIfBwUtilUpThreshold.setDescription("This object defines the upper threshold for the interface bandwidth utilization and when interface bandwidth utilization exceeds this threshold, monitoring of the appropriate modem's service flow will start if there is an asociated enforce-rule present. This object can't be set to a value lower than ccqmCmtsIfBwUtilLoThreshold.")


class _CcqmCmtsIfBwUtilLoThreshold_Type(Unsigned32):
    """Custom type ccqmCmtsIfBwUtilLoThreshold based on Unsigned32"""
    defaultValue = 40

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 99),
    )


_CcqmCmtsIfBwUtilLoThreshold_Type.__name__ = "Unsigned32"
_CcqmCmtsIfBwUtilLoThreshold_Object = MibTableColumn
ccqmCmtsIfBwUtilLoThreshold = _CcqmCmtsIfBwUtilLoThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 1, 3, 1, 1, 2),
    _CcqmCmtsIfBwUtilLoThreshold_Type()
)
ccqmCmtsIfBwUtilLoThreshold.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccqmCmtsIfBwUtilLoThreshold.setStatus("current")
if mibBuilder.loadTexts:
    ccqmCmtsIfBwUtilLoThreshold.setUnits("percent")
if mibBuilder.loadTexts:
    ccqmCmtsIfBwUtilLoThreshold.setDescription("This object defines the lower threshold for the interface bandwidth utilization and when interface bandwidth utilization drops below this threshold, the monitoring of the appropriate modem's service flow will stop. This object can't be set to a value higher than ccqmCmtsIfBwUtilUpThreshold.")
_CcqmCmtsIfBwUtilRowStatus_Type = RowStatus
_CcqmCmtsIfBwUtilRowStatus_Object = MibTableColumn
ccqmCmtsIfBwUtilRowStatus = _CcqmCmtsIfBwUtilRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 1, 3, 1, 1, 3),
    _CcqmCmtsIfBwUtilRowStatus_Type()
)
ccqmCmtsIfBwUtilRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccqmCmtsIfBwUtilRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccqmCmtsIfBwUtilRowStatus.setDescription("The object controls and reflects the status of rows in this table. create-and-wait is not supported. The objects can be changed even when the row status is active(1).")
_CcqmMIBNotificationsPrefix_ObjectIdentity = ObjectIdentity
ccqmMIBNotificationsPrefix = _CcqmMIBNotificationsPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 2)
)
_CcqmMIBNotifications_ObjectIdentity = ObjectIdentity
ccqmMIBNotifications = _CcqmMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 2, 0)
)
_CcqmMIBConformance_ObjectIdentity = ObjectIdentity
ccqmMIBConformance = _CcqmMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 3)
)
_CcqmMIBCompliances_ObjectIdentity = ObjectIdentity
ccqmMIBCompliances = _CcqmMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 3, 1)
)
_CcqmMIBGroups_ObjectIdentity = ObjectIdentity
ccqmMIBGroups = _CcqmMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 3, 2)
)

# Managed Objects groups

ccqmEnfRuleGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 3, 2, 1)
)
ccqmEnfRuleGroup.setObjects(
      *(("CISCO-CABLE-QOS-MONITOR-MIB", "ccqmCmtsEnfRuleRegQoS"),
        ("CISCO-CABLE-QOS-MONITOR-MIB", "ccqmCmtsEnfRuleEnfQos"),
        ("CISCO-CABLE-QOS-MONITOR-MIB", "ccqmCmtsEnfRuleMonDuration"),
        ("CISCO-CABLE-QOS-MONITOR-MIB", "ccqmCmtsEnfRuleSampleRate"),
        ("CISCO-CABLE-QOS-MONITOR-MIB", "ccqmCmtsEnfRulePenaltyPeriod"),
        ("CISCO-CABLE-QOS-MONITOR-MIB", "ccqmCmtsEnfRuleByteCount"),
        ("CISCO-CABLE-QOS-MONITOR-MIB", "ccqmCmtsEnfRuleDirection"),
        ("CISCO-CABLE-QOS-MONITOR-MIB", "ccqmCmtsEnfRuleAutoEnforce"),
        ("CISCO-CABLE-QOS-MONITOR-MIB", "ccqmCmtsEnfRuleRowStatus"))
)
if mibBuilder.loadTexts:
    ccqmEnfRuleGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccqmEnfRuleGroup.setDescription("Group of objects implemented in CMTS providing enforce rule and QoS monitoring information. ")

ccqmEnfRuleViolateGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 3, 2, 2)
)
ccqmEnfRuleViolateGroup.setObjects(
      *(("CISCO-CABLE-QOS-MONITOR-MIB", "ccqmEnfRuleViolateRuleName"),
        ("CISCO-CABLE-QOS-MONITOR-MIB", "ccqmEnfRuleViolateMacAddr"),
        ("CISCO-CABLE-QOS-MONITOR-MIB", "ccqmEnfRuleViolateByteCount"),
        ("CISCO-CABLE-QOS-MONITOR-MIB", "ccqmEnfRuleViolateLastDetectTime"),
        ("CISCO-CABLE-QOS-MONITOR-MIB", "ccqmEnfRuleViolatePenaltyExpTime"),
        ("CISCO-CABLE-QOS-MONITOR-MIB", "ccqmEnfRuleViolateNotifEnable"))
)
if mibBuilder.loadTexts:
    ccqmEnfRuleViolateGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccqmEnfRuleViolateGroup.setDescription("Group of objects implemented in CMTS providing information of enforce rule violations. ")

ccqmEnfRuleGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 3, 2, 4)
)
ccqmEnfRuleGroupRev1.setObjects(
      *(("CISCO-CABLE-QOS-MONITOR-MIB", "ccqmCmtsEnfRuleRegQoS"),
        ("CISCO-CABLE-QOS-MONITOR-MIB", "ccqmCmtsEnfRuleEnfQos"),
        ("CISCO-CABLE-QOS-MONITOR-MIB", "ccqmCmtsEnfRuleMonDuration"),
        ("CISCO-CABLE-QOS-MONITOR-MIB", "ccqmCmtsEnfRuleSampleRate"),
        ("CISCO-CABLE-QOS-MONITOR-MIB", "ccqmCmtsEnfRulePenaltyPeriod"),
        ("CISCO-CABLE-QOS-MONITOR-MIB", "ccqmCmtsEnfRuleDirection"),
        ("CISCO-CABLE-QOS-MONITOR-MIB", "ccqmCmtsEnfRuleAutoEnforce"),
        ("CISCO-CABLE-QOS-MONITOR-MIB", "ccqmCmtsEnfRuleRowStatus"),
        ("CISCO-CABLE-QOS-MONITOR-MIB", "ccqmCmtsEnfRuleAvgRate"),
        ("CISCO-CABLE-QOS-MONITOR-MIB", "ccqmCmtsEnfRuleDocsVer"),
        ("CISCO-CABLE-QOS-MONITOR-MIB", "ccqmCmtsEnfRuleRegSerClassName"),
        ("CISCO-CABLE-QOS-MONITOR-MIB", "ccqmCmtsEnfRuleEnfSerClassName"),
        ("CISCO-CABLE-QOS-MONITOR-MIB", "ccqmCmtsEnfRuleMonType"),
        ("CISCO-CABLE-QOS-MONITOR-MIB", "ccqmCmtsEnfRuleFirstPeakTime"),
        ("CISCO-CABLE-QOS-MONITOR-MIB", "ccqmCmtsEnfRuleFirstDuration"),
        ("CISCO-CABLE-QOS-MONITOR-MIB", "ccqmCmtsEnfRuleFirstAvgRate"),
        ("CISCO-CABLE-QOS-MONITOR-MIB", "ccqmCmtsEnfRuleSecondPeakTime"),
        ("CISCO-CABLE-QOS-MONITOR-MIB", "ccqmCmtsEnfRuleSecondDuration"),
        ("CISCO-CABLE-QOS-MONITOR-MIB", "ccqmCmtsEnfRuleSecondAvgRate"),
        ("CISCO-CABLE-QOS-MONITOR-MIB", "ccqmCmtsEnfRuleOffPeakDuration"),
        ("CISCO-CABLE-QOS-MONITOR-MIB", "ccqmCmtsEnfRuleOffPeakAvgRate"))
)
if mibBuilder.loadTexts:
    ccqmEnfRuleGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    ccqmEnfRuleGroupRev1.setDescription("Group of objects implemented in CMTS providing enforce rule and QoS monitoring information. ")

ccqmCmtsRuleIfBwUtilGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 3, 2, 5)
)
ccqmCmtsRuleIfBwUtilGroup.setObjects(
      *(("CISCO-CABLE-QOS-MONITOR-MIB", "ccqmCmtsIfBwUtilUpThreshold"),
        ("CISCO-CABLE-QOS-MONITOR-MIB", "ccqmCmtsIfBwUtilLoThreshold"),
        ("CISCO-CABLE-QOS-MONITOR-MIB", "ccqmCmtsIfBwUtilRowStatus"))
)
if mibBuilder.loadTexts:
    ccqmCmtsRuleIfBwUtilGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccqmCmtsRuleIfBwUtilGroup.setDescription("Group of objects implemented in CMTS providing information of interface utilization thresholds. ")


# Notification objects

ccqmEnfRuleViolateNotification = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 2, 0, 1)
)
ccqmEnfRuleViolateNotification.setObjects(
      *(("CISCO-CABLE-QOS-MONITOR-MIB", "ccqmEnfRuleViolateMacAddr"),
        ("CISCO-CABLE-QOS-MONITOR-MIB", "ccqmEnfRuleViolateRuleName"),
        ("CISCO-CABLE-QOS-MONITOR-MIB", "ccqmEnfRuleViolatePenaltyExpTime"),
        ("CISCO-CABLE-QOS-MONITOR-MIB", "ccqmEnfRuleViolateByteCount"))
)
if mibBuilder.loadTexts:
    ccqmEnfRuleViolateNotification.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccqmEnfRuleViolateNotification.setDescription("A notification that is sent when the subscriber if found to have violated his enforce rule. This indicates that this subscriber was found to be over consuming resources. If the enforce rule associated with this subscriber has a enforced QoS parameter set configured, the trap also indicates that the QoS parameter set of this subscriber are changed to the enforced QoS parameter set. ")


# Notifications groups

ccqmEnfRuleViolateNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 3, 2, 3)
)
ccqmEnfRuleViolateNotifGroup.setObjects(
    ("CISCO-CABLE-QOS-MONITOR-MIB", "ccqmEnfRuleViolateNotification")
)
if mibBuilder.loadTexts:
    ccqmEnfRuleViolateNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccqmEnfRuleViolateNotifGroup.setDescription("The notification which a CISCO-CABLE-QOS-MONITOR-MIB is required to implement.")


# Agent capabilities


# Module compliance

ccqmCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 3, 1, 1)
)
ccqmCompliance.setObjects(
      *(("CISCO-CABLE-QOS-MONITOR-MIB", "ccqmEnfRuleGroup"),
        ("CISCO-CABLE-QOS-MONITOR-MIB", "ccqmEnfRuleViolateGroup"),
        ("CISCO-CABLE-QOS-MONITOR-MIB", "ccqmEnfRuleViolateNotifGroup"))
)
if mibBuilder.loadTexts:
    ccqmCompliance.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ccqmCompliance.setDescription("The compliance statement for CMTS devices that implement the Qos Monitoring feature. ")

ccqmComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 341, 3, 1, 2)
)
ccqmComplianceRev1.setObjects(
      *(("CISCO-CABLE-QOS-MONITOR-MIB", "ccqmEnfRuleGroupRev1"),
        ("CISCO-CABLE-QOS-MONITOR-MIB", "ccqmEnfRuleViolateGroup"),
        ("CISCO-CABLE-QOS-MONITOR-MIB", "ccqmCmtsRuleIfBwUtilGroup"),
        ("CISCO-CABLE-QOS-MONITOR-MIB", "ccqmEnfRuleViolateNotifGroup"))
)
if mibBuilder.loadTexts:
    ccqmComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccqmComplianceRev1.setDescription("The compliance statement for CMTS devices that implement the Qos Monitoring feature. ")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CABLE-QOS-MONITOR-MIB",
    **{"CCQMRuleDirection": CCQMRuleDirection,
       "ciscoCableQosMonitorMIB": ciscoCableQosMonitorMIB,
       "ciscoCableQosMonitorMIBObjects": ciscoCableQosMonitorMIBObjects,
       "ccqmEnforceRuleObjects": ccqmEnforceRuleObjects,
       "ccqmCmtsEnforceRuleTable": ccqmCmtsEnforceRuleTable,
       "ccqmCmtsEnforceRuleEntry": ccqmCmtsEnforceRuleEntry,
       "ccqmCmtsEnfRuleName": ccqmCmtsEnfRuleName,
       "ccqmCmtsEnfRuleRegQoS": ccqmCmtsEnfRuleRegQoS,
       "ccqmCmtsEnfRuleEnfQos": ccqmCmtsEnfRuleEnfQos,
       "ccqmCmtsEnfRuleMonDuration": ccqmCmtsEnfRuleMonDuration,
       "ccqmCmtsEnfRuleSampleRate": ccqmCmtsEnfRuleSampleRate,
       "ccqmCmtsEnfRulePenaltyPeriod": ccqmCmtsEnfRulePenaltyPeriod,
       "ccqmCmtsEnfRuleByteCount": ccqmCmtsEnfRuleByteCount,
       "ccqmCmtsEnfRuleDirection": ccqmCmtsEnfRuleDirection,
       "ccqmCmtsEnfRuleAutoEnforce": ccqmCmtsEnfRuleAutoEnforce,
       "ccqmCmtsEnfRuleRowStatus": ccqmCmtsEnfRuleRowStatus,
       "ccqmCmtsEnfRuleAvgRate": ccqmCmtsEnfRuleAvgRate,
       "ccqmCmtsEnfRuleDocsVer": ccqmCmtsEnfRuleDocsVer,
       "ccqmCmtsEnfRuleRegSerClassName": ccqmCmtsEnfRuleRegSerClassName,
       "ccqmCmtsEnfRuleEnfSerClassName": ccqmCmtsEnfRuleEnfSerClassName,
       "ccqmCmtsEnfRuleMonType": ccqmCmtsEnfRuleMonType,
       "ccqmCmtsEnfRuleFirstPeakTime": ccqmCmtsEnfRuleFirstPeakTime,
       "ccqmCmtsEnfRuleFirstDuration": ccqmCmtsEnfRuleFirstDuration,
       "ccqmCmtsEnfRuleFirstAvgRate": ccqmCmtsEnfRuleFirstAvgRate,
       "ccqmCmtsEnfRuleSecondPeakTime": ccqmCmtsEnfRuleSecondPeakTime,
       "ccqmCmtsEnfRuleSecondDuration": ccqmCmtsEnfRuleSecondDuration,
       "ccqmCmtsEnfRuleSecondAvgRate": ccqmCmtsEnfRuleSecondAvgRate,
       "ccqmCmtsEnfRuleOffPeakDuration": ccqmCmtsEnfRuleOffPeakDuration,
       "ccqmCmtsEnfRuleOffPeakAvgRate": ccqmCmtsEnfRuleOffPeakAvgRate,
       "ccqmRuleViolateObjects": ccqmRuleViolateObjects,
       "ccqmEnfRuleViolateTable": ccqmEnfRuleViolateTable,
       "ccqmEnfRuleViolateEntry": ccqmEnfRuleViolateEntry,
       "ccqmEnfRuleViolateID": ccqmEnfRuleViolateID,
       "ccqmEnfRuleViolateMacAddr": ccqmEnfRuleViolateMacAddr,
       "ccqmEnfRuleViolateRuleName": ccqmEnfRuleViolateRuleName,
       "ccqmEnfRuleViolateByteCount": ccqmEnfRuleViolateByteCount,
       "ccqmEnfRuleViolateLastDetectTime": ccqmEnfRuleViolateLastDetectTime,
       "ccqmEnfRuleViolatePenaltyExpTime": ccqmEnfRuleViolatePenaltyExpTime,
       "ccqmEnfRuleViolateNotifEnable": ccqmEnfRuleViolateNotifEnable,
       "ccqmRuleIfBwUtilObjects": ccqmRuleIfBwUtilObjects,
       "ccqmCmtsIfBwUtilTable": ccqmCmtsIfBwUtilTable,
       "ccqmCmtsIfBwUtilEntry": ccqmCmtsIfBwUtilEntry,
       "ccqmCmtsIfBwUtilUpThreshold": ccqmCmtsIfBwUtilUpThreshold,
       "ccqmCmtsIfBwUtilLoThreshold": ccqmCmtsIfBwUtilLoThreshold,
       "ccqmCmtsIfBwUtilRowStatus": ccqmCmtsIfBwUtilRowStatus,
       "ccqmMIBNotificationsPrefix": ccqmMIBNotificationsPrefix,
       "ccqmMIBNotifications": ccqmMIBNotifications,
       "ccqmEnfRuleViolateNotification": ccqmEnfRuleViolateNotification,
       "ccqmMIBConformance": ccqmMIBConformance,
       "ccqmMIBCompliances": ccqmMIBCompliances,
       "ccqmCompliance": ccqmCompliance,
       "ccqmComplianceRev1": ccqmComplianceRev1,
       "ccqmMIBGroups": ccqmMIBGroups,
       "ccqmEnfRuleGroup": ccqmEnfRuleGroup,
       "ccqmEnfRuleViolateGroup": ccqmEnfRuleViolateGroup,
       "ccqmEnfRuleViolateNotifGroup": ccqmEnfRuleViolateNotifGroup,
       "ccqmEnfRuleGroupRev1": ccqmEnfRuleGroupRev1,
       "ccqmCmtsRuleIfBwUtilGroup": ccqmCmtsRuleIfBwUtilGroup}
)
