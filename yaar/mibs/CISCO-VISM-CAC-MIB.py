# SNMP MIB module (CISCO-VISM-CAC-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-VISM-CAC-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:12:00 2026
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

(vismChanCnfGrp,
 voice) = mibBuilder.importSymbols(
    "BASIS-MIB",
    "vismChanCnfGrp",
    "voice")

(ciscoWan,) = mibBuilder.importSymbols(
    "CISCOWAN-SMI",
    "ciscoWan")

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

ciscoVismCacMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 96)
)
if mibBuilder.loadTexts:
    ciscoVismCacMIB.setRevisions(
        ("2004-02-20 00:00",
         "2003-06-18 00:00")
    )
if mibBuilder.loadTexts:
    ciscoVismCacMIB.setLastUpdated("200402200000Z")
if mibBuilder.loadTexts:
    ciscoVismCacMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoVismCacMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoVismCacMIB.setDescription("The MIB module containing the CAC information for VISM service module.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_VismChanCacTable_Object = MibTable
vismChanCacTable = _VismChanCacTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 3)
)
if mibBuilder.loadTexts:
    vismChanCacTable.setStatus("current")
if mibBuilder.loadTexts:
    vismChanCacTable.setDescription("This table defines the CAC success or failure statistics. CAC functionality is applied on a per PVC(Permanent virtual circuit) basis for accepting the new calls in a switching model (i.e when CRCX(CreateConnection) message is received from the call agent) and when adding a new binding between a CID(Channel Identifier) and a PVC in the AAL2 trunking application ('addcid' command). In both switching and trunking models, the CAC functionality is applied for upspeeding the connections due to the detection of fax/modem tone on a connection configured with voice compression. The entries in this table are implicitly created and deleted with the creation and deletion of entries in vismChanCnfGrpEntry (defined in CISCO-VISM-CONN-MIB MIB). ")
_VismChanCacEntry_Object = MibTableRow
vismChanCacEntry = _VismChanCacEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 3, 1)
)
vismChanCacEntry.setIndexNames(
    (0, "CISCO-VISM-CAC-MIB", "vismChanNum"),
)
if mibBuilder.loadTexts:
    vismChanCacEntry.setStatus("current")
if mibBuilder.loadTexts:
    vismChanCacEntry.setDescription("Each entry in this table corresponds to a PVC, since the CAC functionality is applied on a per PVC basis. The bandwidth is allocated on a per PVC basis and the connection admission control is done by comparing the available bandwidth on a PVC with the required bandwidth as a result of new connection setup request or upspeed request. ")


class _VismChanNum_Type(Integer32):
    """Custom type vismChanNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(131, 510),
    )


_VismChanNum_Type.__name__ = "Integer32"
_VismChanNum_Object = MibTableColumn
vismChanNum = _VismChanNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 3, 1, 1),
    _VismChanNum_Type()
)
vismChanNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismChanNum.setStatus("current")
if mibBuilder.loadTexts:
    vismChanNum.setDescription("This attribute defines the index for the vismChanCac Table. The LCN(Logical channel number) number is the same as the LCN value used as the index for the vismChanCnfGrpTable (defined in CISCO-VISM-CONN-MIB MIB) i.e. vismCnfChanNum. ")


class _VismChanCacMaster_Type(Integer32):
    """Custom type vismChanCacMaster based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("master", 1),
          ("slave", 2))
    )


_VismChanCacMaster_Type.__name__ = "Integer32"
_VismChanCacMaster_Object = MibTableColumn
vismChanCacMaster = _VismChanCacMaster_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 3, 1, 2),
    _VismChanCacMaster_Type()
)
vismChanCacMaster.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismChanCacMaster.setStatus("current")
if mibBuilder.loadTexts:
    vismChanCacMaster.setDescription("This attribute defines whether the PVC is the master end or slave end. CAC functionality is applied only at the master end of the PVC. It is not necessary if the PVC end is configured as the slave end. This is to prevent the glare condition resulting from the simultaneous allocation of the same bandwidth for different calls from both ends. This parameter is applicable only in the trunking mode. ")
_VismChanCacPassedCons_Type = Counter32
_VismChanCacPassedCons_Object = MibTableColumn
vismChanCacPassedCons = _VismChanCacPassedCons_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 3, 1, 3),
    _VismChanCacPassedCons_Type()
)
vismChanCacPassedCons.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismChanCacPassedCons.setStatus("current")
if mibBuilder.loadTexts:
    vismChanCacPassedCons.setDescription("This attribute defines the count of connections that passed successfully the CAC function. CAC functionality is applied either due to 1) The CRCX message sent to VISM from the Call Agent to set up a new connection OR at the time of 'addcid' command in AAL2 trunking application. 2) Upspeed request due to fax/modem tone detection on a connection configured for compression. ")
_VismChanCacRejectedCons_Type = Counter32
_VismChanCacRejectedCons_Object = MibTableColumn
vismChanCacRejectedCons = _VismChanCacRejectedCons_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 3, 1, 4),
    _VismChanCacRejectedCons_Type()
)
vismChanCacRejectedCons.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismChanCacRejectedCons.setStatus("current")
if mibBuilder.loadTexts:
    vismChanCacRejectedCons.setDescription("This attribute defines the count of connections that got rejected due to CAC function. The CAC rejection was due to the bandwidth not being available on a given PVC. ")


class _VismChanCacRejectionPolicy_Type(Integer32):
    """Custom type vismChanCacRejectionPolicy based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("delete", 1),
          ("maintain", 2),
          ("unspecified", 3))
    )


_VismChanCacRejectionPolicy_Type.__name__ = "Integer32"
_VismChanCacRejectionPolicy_Object = MibTableColumn
vismChanCacRejectionPolicy = _VismChanCacRejectionPolicy_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 3, 1, 5),
    _VismChanCacRejectionPolicy_Type()
)
vismChanCacRejectionPolicy.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismChanCacRejectionPolicy.setStatus("current")
if mibBuilder.loadTexts:
    vismChanCacRejectionPolicy.setDescription("This attribute defines the policy that needs to be applied once the CAC function rejects the upspeeding of a connection, due to a fax/modem switchover request. The applicable options are 'delete' - to delete the connection that got rejected by CAC for upspeed. 'maintain' - to maintain the connection with the prior compression scheme. 'unspecified' - The CAC rejection policy as defined in the card level object vismCacRejectionPolicy(defined in CISCO-VISM-MODULE-MIB MIB) will be used, else the value of this object will be used. Note that the default value of maintaining the prior encoding scheme is applicable in the trunking application only since the connection is not deleted after the fax/modem switchover.In the case of switching application, the connection is deleted after the fax/modem switchover. Configuring this object will not have any affect when card level CAC object vismCacEnable(defined in CISCO-VISM-MODULE-MIB MIB) is disabled. ")


class _VismChanCarrierLossPolicy_Type(Integer32):
    """Custom type vismChanCarrierLossPolicy based on Integer32"""
    defaultValue = 3

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("previousCodec", 1),
          ("upspeedCodec", 2),
          ("unspecified", 3))
    )


_VismChanCarrierLossPolicy_Type.__name__ = "Integer32"
_VismChanCarrierLossPolicy_Object = MibTableColumn
vismChanCarrierLossPolicy = _VismChanCarrierLossPolicy_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 3, 1, 6),
    _VismChanCarrierLossPolicy_Type()
)
vismChanCarrierLossPolicy.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismChanCarrierLossPolicy.setStatus("current")
if mibBuilder.loadTexts:
    vismChanCarrierLossPolicy.setDescription("This object defines the policy that needs to be applied when a carrier loss is detected. The possible policies are defined as follows: 'previousCodec' - switch to the pre-upspeed codec when a a carrier loss is detected. 'upspeedCodec' - remain with the upspeed codec when a carrier loss is detected. 'unspecified' - The card level object value vismCarrierLossPolicy(defined in CISCO-VISM-MODULE-MIB MIB) will be used. Configuring this object will not have any affect when card level CAC object vismCacEnable (defined in CISCO-VISM-MODULE-MIB MIB) is disabled. ")


class _VismChanVADTolerance_Type(Integer32):
    """Custom type vismChanVADTolerance based on Integer32"""
    defaultValue = 100

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 10000),
    )


_VismChanVADTolerance_Type.__name__ = "Integer32"
_VismChanVADTolerance_Object = MibTableColumn
vismChanVADTolerance = _VismChanVADTolerance_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 3, 1, 7),
    _VismChanVADTolerance_Type()
)
vismChanVADTolerance.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismChanVADTolerance.setStatus("current")
if mibBuilder.loadTexts:
    vismChanVADTolerance.setUnits("0.0001 percentage")
if mibBuilder.loadTexts:
    vismChanVADTolerance.setDescription("The value in this object refers to the customer accepted drop rate for voice connections when the bandwidth usage exceeds allowed value. A value of zero indicates the card level object vismVADTolerance(defined in CISCO-VISM-MODULE-MIB MIB) value will be used. Configuring this object will not have any affect when card level CAC object vismCacEnable(defined in CISCO-VISM-MODULE-MIB MIB) is disabled. ")


class _VismChanVADDutyCycle_Type(Integer32):
    """Custom type vismChanVADDutyCycle based on Integer32"""
    defaultValue = 61

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_VismChanVADDutyCycle_Type.__name__ = "Integer32"
_VismChanVADDutyCycle_Object = MibTableColumn
vismChanVADDutyCycle = _VismChanVADDutyCycle_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 3, 1, 8),
    _VismChanVADDutyCycle_Type()
)
vismChanVADDutyCycle.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismChanVADDutyCycle.setStatus("current")
if mibBuilder.loadTexts:
    vismChanVADDutyCycle.setUnits("0.01 percentage")
if mibBuilder.loadTexts:
    vismChanVADDutyCycle.setDescription("This object refers to the talk-spurts duty cycle. A value of zero indicates the card level object vismVADDutyCycle(defined in CISCO-VISM-MODULE-MIB MIB) value will be used. Configuring this object will not have any affect when card level CAC object vismCacEnable(defined in CISCO-VISM-MODULE-MIB MIB) is disabled. ")


class _NetworkCacConfigState_Type(Integer32):
    """Custom type networkCacConfigState based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("ok", 1),
          ("notOk", 2))
    )


_NetworkCacConfigState_Type.__name__ = "Integer32"
_NetworkCacConfigState_Object = MibTableColumn
networkCacConfigState = _NetworkCacConfigState_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 3, 1, 9),
    _NetworkCacConfigState_Type()
)
networkCacConfigState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    networkCacConfigState.setStatus("current")
if mibBuilder.loadTexts:
    networkCacConfigState.setDescription("This attribute defines whether the originating and terminating VISMs are configured properly or not, by default the configuration is assumed to be 'ok' and this object is set to 'ok', if later during upspeed if we discover that both the originating and terminating VISMs are configured as either CAC master or slave then it is considered as an invalid configuration and this object will be set to 'notOk' and trapNetworkCacConfigState(defined in CISCO-VISM-TRAPS-MIB MIB) change trap will be sent. This parameter is applicable only in trunking applications. ")
_VismCardCacFailuresGrp_ObjectIdentity = ObjectIdentity
vismCardCacFailuresGrp = _VismCardCacFailuresGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 20)
)
_VismPortCacPvcAddFailures_Type = Counter32
_VismPortCacPvcAddFailures_Object = MibScalar
vismPortCacPvcAddFailures = _VismPortCacPvcAddFailures_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 20, 1),
    _VismPortCacPvcAddFailures_Type()
)
vismPortCacPvcAddFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismPortCacPvcAddFailures.setStatus("current")
if mibBuilder.loadTexts:
    vismPortCacPvcAddFailures.setDescription("Total number of attempts to add or modify a PVC to VISM virtual port that were rejected by port level CAC. ")
_VismPortCacSvcAddFailures_Type = Counter32
_VismPortCacSvcAddFailures_Object = MibScalar
vismPortCacSvcAddFailures = _VismPortCacSvcAddFailures_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 20, 2),
    _VismPortCacSvcAddFailures_Type()
)
vismPortCacSvcAddFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismPortCacSvcAddFailures.setStatus("current")
if mibBuilder.loadTexts:
    vismPortCacSvcAddFailures.setDescription("Total number of attempts to add a SVC (Switched Virtual Circuit) to VISM virtual port that were rejected by port level CAC. ")
_VismVcCacPvcFailures_Type = Counter32
_VismVcCacPvcFailures_Object = MibScalar
vismVcCacPvcFailures = _VismVcCacPvcFailures_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 20, 3),
    _VismVcCacPvcFailures_Type()
)
vismVcCacPvcFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismVcCacPvcFailures.setStatus("current")
if mibBuilder.loadTexts:
    vismVcCacPvcFailures.setDescription("Total number of attempts to admit voice connections over bearer PVC connections that were rejected by voice CAC. It is sum of all voice CAC failures for all VISM bearer PVC connections. ")
_VismVcCacPvcUpspeedFailures_Type = Counter32
_VismVcCacPvcUpspeedFailures_Object = MibScalar
vismVcCacPvcUpspeedFailures = _VismVcCacPvcUpspeedFailures_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 20, 4),
    _VismVcCacPvcUpspeedFailures_Type()
)
vismVcCacPvcUpspeedFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismVcCacPvcUpspeedFailures.setStatus("current")
if mibBuilder.loadTexts:
    vismVcCacPvcUpspeedFailures.setDescription("Total number of attempts to upspeed voice connections over bearer PVC connections that were rejected by port level CAC. ")
_VismPortCacSvcUpspeedFailures_Type = Counter32
_VismPortCacSvcUpspeedFailures_Object = MibScalar
vismPortCacSvcUpspeedFailures = _VismPortCacSvcUpspeedFailures_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 20, 5),
    _VismPortCacSvcUpspeedFailures_Type()
)
vismPortCacSvcUpspeedFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismPortCacSvcUpspeedFailures.setStatus("current")
if mibBuilder.loadTexts:
    vismPortCacSvcUpspeedFailures.setDescription("Total number of attempts to upspeed voice connections over bearer SVC connections that were rejected by port level CAC. ")
_CiscoVismCacMIBConformance_ObjectIdentity = ObjectIdentity
ciscoVismCacMIBConformance = _CiscoVismCacMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 96, 2)
)
_CiscoVismCacMIBGroups_ObjectIdentity = ObjectIdentity
ciscoVismCacMIBGroups = _CiscoVismCacMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 96, 2, 1)
)
_CiscoVismCacMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoVismCacMIBCompliances = _CiscoVismCacMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 96, 2, 2)
)

# Managed Objects groups

ciscoVismChanCacGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 96, 2, 1, 1)
)
ciscoVismChanCacGroup.setObjects(
      *(("CISCO-VISM-CAC-MIB", "vismChanNum"),
        ("CISCO-VISM-CAC-MIB", "vismChanCacMaster"),
        ("CISCO-VISM-CAC-MIB", "vismChanCacPassedCons"),
        ("CISCO-VISM-CAC-MIB", "vismChanCacRejectedCons"),
        ("CISCO-VISM-CAC-MIB", "vismChanCacRejectionPolicy"),
        ("CISCO-VISM-CAC-MIB", "vismChanCarrierLossPolicy"),
        ("CISCO-VISM-CAC-MIB", "vismChanVADTolerance"),
        ("CISCO-VISM-CAC-MIB", "vismChanVADDutyCycle"),
        ("CISCO-VISM-CAC-MIB", "networkCacConfigState"))
)
if mibBuilder.loadTexts:
    ciscoVismChanCacGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVismChanCacGroup.setDescription("A collection of objects providing CAC feature on PVC. ")

ciscoVismCardCacFailuresGrp = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 96, 2, 1, 2)
)
ciscoVismCardCacFailuresGrp.setObjects(
      *(("CISCO-VISM-CAC-MIB", "vismPortCacPvcAddFailures"),
        ("CISCO-VISM-CAC-MIB", "vismPortCacSvcAddFailures"),
        ("CISCO-VISM-CAC-MIB", "vismVcCacPvcFailures"),
        ("CISCO-VISM-CAC-MIB", "vismVcCacPvcUpspeedFailures"),
        ("CISCO-VISM-CAC-MIB", "vismPortCacSvcUpspeedFailures"))
)
if mibBuilder.loadTexts:
    ciscoVismCardCacFailuresGrp.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVismCardCacFailuresGrp.setDescription("A collection of objects providing CAC statistics for both SVC and PVC connection. ")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoVismCacCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 96, 2, 2, 1)
)
ciscoVismCacCompliance.setObjects(
      *(("CISCO-VISM-CAC-MIB", "ciscoVismChanCacGroup"),
        ("CISCO-VISM-CAC-MIB", "ciscoVismCardCacFailuresGrp"))
)
if mibBuilder.loadTexts:
    ciscoVismCacCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoVismCacCompliance.setDescription("The compliance statement for objects related to VISM CAC module.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-VISM-CAC-MIB",
    **{"vismChanCacTable": vismChanCacTable,
       "vismChanCacEntry": vismChanCacEntry,
       "vismChanNum": vismChanNum,
       "vismChanCacMaster": vismChanCacMaster,
       "vismChanCacPassedCons": vismChanCacPassedCons,
       "vismChanCacRejectedCons": vismChanCacRejectedCons,
       "vismChanCacRejectionPolicy": vismChanCacRejectionPolicy,
       "vismChanCarrierLossPolicy": vismChanCarrierLossPolicy,
       "vismChanVADTolerance": vismChanVADTolerance,
       "vismChanVADDutyCycle": vismChanVADDutyCycle,
       "networkCacConfigState": networkCacConfigState,
       "vismCardCacFailuresGrp": vismCardCacFailuresGrp,
       "vismPortCacPvcAddFailures": vismPortCacPvcAddFailures,
       "vismPortCacSvcAddFailures": vismPortCacSvcAddFailures,
       "vismVcCacPvcFailures": vismVcCacPvcFailures,
       "vismVcCacPvcUpspeedFailures": vismVcCacPvcUpspeedFailures,
       "vismPortCacSvcUpspeedFailures": vismPortCacSvcUpspeedFailures,
       "ciscoVismCacMIB": ciscoVismCacMIB,
       "ciscoVismCacMIBConformance": ciscoVismCacMIBConformance,
       "ciscoVismCacMIBGroups": ciscoVismCacMIBGroups,
       "ciscoVismChanCacGroup": ciscoVismChanCacGroup,
       "ciscoVismCardCacFailuresGrp": ciscoVismCardCacFailuresGrp,
       "ciscoVismCacMIBCompliances": ciscoVismCacMIBCompliances,
       "ciscoVismCacCompliance": ciscoVismCacCompliance}
)
