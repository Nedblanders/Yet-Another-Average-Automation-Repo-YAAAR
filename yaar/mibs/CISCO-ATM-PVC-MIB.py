# SNMP MIB module (CISCO-ATM-PVC-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ATM-PVC-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:06:14 2026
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
 RowStatus,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoAtmPvcMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 94)
)
if mibBuilder.loadTexts:
    ciscoAtmPvcMIB.setRevisions(
        ("2002-04-11 00:00",
         "1997-11-18 00:00")
    )
if mibBuilder.loadTexts:
    ciscoAtmPvcMIB.setLastUpdated("200204110000Z")
if mibBuilder.loadTexts:
    ciscoAtmPvcMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoAtmPvcMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134-1706 USA Tel: +1 800 553-NETS E-mail: cs-atm@cisco.com")
if mibBuilder.loadTexts:
    ciscoAtmPvcMIB.setDescription(" PVC's (Permanent Virtual Channel) can carry bridged PDUs (BPDUs) using the encapsulation method detailed in RFC1483. This is an alternative to using LAN Emulation to transfer BPDUs. This MIB allows users to configure a PVC on an ATM uplink card of a Catalyst 5000 device, and then bind that PVC to a Virtual LAN (VLAN). ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoAtmPvcMIBObjects_ObjectIdentity = ObjectIdentity
ciscoAtmPvcMIBObjects = _CiscoAtmPvcMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 94, 1)
)
_CiscoAtmPvcCreateBindGroup_ObjectIdentity = ObjectIdentity
ciscoAtmPvcCreateBindGroup = _CiscoAtmPvcCreateBindGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 94, 1, 1)
)
_CapvcTable_Object = MibTable
capvcTable = _CapvcTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 94, 1, 1, 1)
)
if mibBuilder.loadTexts:
    capvcTable.setStatus("current")
if mibBuilder.loadTexts:
    capvcTable.setDescription("A table of all the PVCs configured on an ATM uplink card.")
_CapvcEntry_Object = MibTableRow
capvcEntry = _CapvcEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 94, 1, 1, 1, 1)
)
capvcEntry.setIndexNames(
    (0, "CISCO-ATM-PVC-MIB", "capvcPort"),
    (0, "CISCO-ATM-PVC-MIB", "capvcVPI"),
    (0, "CISCO-ATM-PVC-MIB", "capvcVCI"),
)
if mibBuilder.loadTexts:
    capvcEntry.setStatus("current")
if mibBuilder.loadTexts:
    capvcEntry.setDescription(" An entry in the PVC table containing information about a single PVC that has been configured. To create a PVC at an ATM interface and bind it to a VLAN, either of the following procedures are used : Multi step process (1) The management application creates a PVC entry in the capvcTable by setting the capvcRowStatus to createAndWait(5). This may fail for the following reasons: - The selected vpi/vci is already being used. - The selected port is not available. Otherwise, the agent creates a row and reserves the vpi/vci on that port. (2) The manager then sets the values for the capvcVlanId, capvcType and optionally, the capvcPCR, capvcOAM and capvcFrequency. (3) The manager activates the PVC by setting the capvcRowStatus to active(1). One-Shot PVC establishment (1) A PVC may also be established in one step by a set-request with all necessary PVC parameter values and the capvcRowStatus set to createAndGo(4). In contrast to the multi step process which allows for detailed error checking (i.e., set errors are explicitly linked to particular resource acquisition failures), the one-shot PVC establishment performs the setup on one operation but does not have the advantage of step-wise error checking. PVC Retirement A PVC is released by setting the capvcRowStatus to destroy(6), and the agent may release all associated resources. ")
_CapvcPort_Type = Unsigned32
_CapvcPort_Object = MibTableColumn
capvcPort = _CapvcPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 94, 1, 1, 1, 1, 1),
    _CapvcPort_Type()
)
capvcPort.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    capvcPort.setStatus("current")
if mibBuilder.loadTexts:
    capvcPort.setDescription(" The port number in the ATM module on which this PVC is being configured. ")


class _CapvcVPI_Type(Unsigned32):
    """Custom type capvcVPI based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4095),
    )


_CapvcVPI_Type.__name__ = "Unsigned32"
_CapvcVPI_Object = MibTableColumn
capvcVPI = _CapvcVPI_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 94, 1, 1, 1, 1, 2),
    _CapvcVPI_Type()
)
capvcVPI.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    capvcVPI.setStatus("current")
if mibBuilder.loadTexts:
    capvcVPI.setDescription(" The Virtual Path Identifier for the PVC. ")


class _CapvcVCI_Type(Unsigned32):
    """Custom type capvcVCI based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CapvcVCI_Type.__name__ = "Unsigned32"
_CapvcVCI_Object = MibTableColumn
capvcVCI = _CapvcVCI_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 94, 1, 1, 1, 1, 3),
    _CapvcVCI_Type()
)
capvcVCI.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    capvcVCI.setStatus("current")
if mibBuilder.loadTexts:
    capvcVCI.setDescription(" The Virtual Channel Identifier for the PVC. ")


class _CapvcVCD_Type(Unsigned32):
    """Custom type capvcVCD based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4095),
    )


_CapvcVCD_Type.__name__ = "Unsigned32"
_CapvcVCD_Object = MibTableColumn
capvcVCD = _CapvcVCD_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 94, 1, 1, 1, 1, 4),
    _CapvcVCD_Type()
)
capvcVCD.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    capvcVCD.setStatus("current")
if mibBuilder.loadTexts:
    capvcVCD.setDescription(" This is the Virtual Channel Descriptor, a value which uniquely identifies the PVC. This is a read-only variable and is not set by the user. When the PVC is created successfully, it is assigned a unique VCD number by the system.")


class _CapvcType_Type(Integer32):
    """Custom type capvcType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("aal5snap", 1),
          ("ilmi", 2),
          ("qsaal", 3))
    )


_CapvcType_Type.__name__ = "Integer32"
_CapvcType_Object = MibTableColumn
capvcType = _CapvcType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 94, 1, 1, 1, 1, 5),
    _CapvcType_Type()
)
capvcType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    capvcType.setStatus("current")
if mibBuilder.loadTexts:
    capvcType.setDescription(" The type of traffic that will flow through the PVC. The user can configure the PVC as: (1) aal5snap PVC which carries network interconnect traffic over ATM AAL5 (RFC1483). (2) ilmi PVC which carries Interim Link Management Interface protocol traffic. (3) qsaal PVC which carries ATM UNI 3.x signalling traffic. ")


class _CapvcPCR_Type(Unsigned32):
    """Custom type capvcPCR based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 155000),
    )


_CapvcPCR_Type.__name__ = "Unsigned32"
_CapvcPCR_Object = MibTableColumn
capvcPCR = _CapvcPCR_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 94, 1, 1, 1, 1, 6),
    _CapvcPCR_Type()
)
capvcPCR.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    capvcPCR.setStatus("current")
if mibBuilder.loadTexts:
    capvcPCR.setUnits("kbps")
if mibBuilder.loadTexts:
    capvcPCR.setDescription(" The Peak Cell Rate for the PVC. This value denotes the bandwidth allocated for this PVC. The default value for this field is the maximum speed of the interface. This is 155000 Kbps for an OC3 Module and 45000 Kbps for a DS3 Module. ")


class _CapvcOAM_Type(TruthValue):
    """Custom type capvcOAM based on TruthValue"""
    defaultValue = 2


_CapvcOAM_Type.__name__ = "TruthValue"
_CapvcOAM_Object = MibTableColumn
capvcOAM = _CapvcOAM_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 94, 1, 1, 1, 1, 7),
    _CapvcOAM_Type()
)
capvcOAM.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    capvcOAM.setStatus("current")
if mibBuilder.loadTexts:
    capvcOAM.setDescription(" A boolean that indicates if a F5 OAM loopback cell will be sent on this PVC or not. The default value for this field is false. ")


class _CapvcFrequency_Type(Unsigned32):
    """Custom type capvcFrequency based on Unsigned32"""
    defaultValue = 10


_CapvcFrequency_Type.__name__ = "Unsigned32"
_CapvcFrequency_Object = MibTableColumn
capvcFrequency = _CapvcFrequency_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 94, 1, 1, 1, 1, 8),
    _CapvcFrequency_Type()
)
capvcFrequency.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    capvcFrequency.setStatus("current")
if mibBuilder.loadTexts:
    capvcFrequency.setUnits("seconds")
if mibBuilder.loadTexts:
    capvcFrequency.setDescription(" Indicates how often will a F5 OAM loopback cell be transmitted. If the value of capvcOAM is true, then the default value for this variable is 10 seconds. If the value of capvcOAM is false, then this variable is ignored. ")


class _CapvcVlanId_Type(Unsigned32):
    """Custom type capvcVlanId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1024),
    )


_CapvcVlanId_Type.__name__ = "Unsigned32"
_CapvcVlanId_Object = MibTableColumn
capvcVlanId = _CapvcVlanId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 94, 1, 1, 1, 1, 9),
    _CapvcVlanId_Type()
)
capvcVlanId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    capvcVlanId.setStatus("current")
if mibBuilder.loadTexts:
    capvcVlanId.setDescription(" The VLAN number of the VLAN that the PVC is bound to. Binding a PVC say with VCD number x, to a VLAN with a VlanId y, causes the traffic on VLAN y to pass through PVC x. Also a PVC that is bound to a VLAN can be unbound by the user. After the unbind operation the VLAN traffic stops flowing through the PVC. If the user changes the value of this variable then the PVC is unbound from the original VLAN and bound to the new VLAN. ")
_CapvcRowStatus_Type = RowStatus
_CapvcRowStatus_Object = MibTableColumn
capvcRowStatus = _CapvcRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 94, 1, 1, 1, 1, 10),
    _CapvcRowStatus_Type()
)
capvcRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    capvcRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    capvcRowStatus.setDescription(" This object is used to create, delete or modify a row in this table. To create a new PVC, this object is initially set to 'createAndWait' or 'createAndGo'. This object must not be set to 'active' unless the following columnar objects exist in this row: capvcType and capvcVlanId. To delete a row, this object is set to 'destroy'(6).")
_CiscoAtmPvcMIBConformance_ObjectIdentity = ObjectIdentity
ciscoAtmPvcMIBConformance = _CiscoAtmPvcMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 94, 3)
)
_CiscoAtmPvcMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoAtmPvcMIBCompliances = _CiscoAtmPvcMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 94, 3, 1)
)
_CiscoAtmPvcMIBGroups_ObjectIdentity = ObjectIdentity
ciscoAtmPvcMIBGroups = _CiscoAtmPvcMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 94, 3, 2)
)

# Managed Objects groups

ciscoAtmPvcMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 94, 3, 2, 1)
)
ciscoAtmPvcMIBGroup.setObjects(
      *(("CISCO-ATM-PVC-MIB", "capvcVCD"),
        ("CISCO-ATM-PVC-MIB", "capvcType"),
        ("CISCO-ATM-PVC-MIB", "capvcPCR"),
        ("CISCO-ATM-PVC-MIB", "capvcOAM"),
        ("CISCO-ATM-PVC-MIB", "capvcFrequency"),
        ("CISCO-ATM-PVC-MIB", "capvcVlanId"),
        ("CISCO-ATM-PVC-MIB", "capvcRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoAtmPvcMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmPvcMIBGroup.setDescription(" A collection of objects providing ATM PVC configuration and VLAN binding. ")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoAtmPvcMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 94, 3, 1, 1)
)
ciscoAtmPvcMIBCompliance.setObjects(
    ("CISCO-ATM-PVC-MIB", "ciscoAtmPvcMIBGroup")
)
if mibBuilder.loadTexts:
    ciscoAtmPvcMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoAtmPvcMIBCompliance.setDescription(" The compliance statement for entities which implement the Cisco Atm PVC MIB. This MIB is mandatory for all ATM uplink cards on the Catalyst 5000 device. ")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ATM-PVC-MIB",
    **{"ciscoAtmPvcMIB": ciscoAtmPvcMIB,
       "ciscoAtmPvcMIBObjects": ciscoAtmPvcMIBObjects,
       "ciscoAtmPvcCreateBindGroup": ciscoAtmPvcCreateBindGroup,
       "capvcTable": capvcTable,
       "capvcEntry": capvcEntry,
       "capvcPort": capvcPort,
       "capvcVPI": capvcVPI,
       "capvcVCI": capvcVCI,
       "capvcVCD": capvcVCD,
       "capvcType": capvcType,
       "capvcPCR": capvcPCR,
       "capvcOAM": capvcOAM,
       "capvcFrequency": capvcFrequency,
       "capvcVlanId": capvcVlanId,
       "capvcRowStatus": capvcRowStatus,
       "ciscoAtmPvcMIBConformance": ciscoAtmPvcMIBConformance,
       "ciscoAtmPvcMIBCompliances": ciscoAtmPvcMIBCompliances,
       "ciscoAtmPvcMIBCompliance": ciscoAtmPvcMIBCompliance,
       "ciscoAtmPvcMIBGroups": ciscoAtmPvcMIBGroups,
       "ciscoAtmPvcMIBGroup": ciscoAtmPvcMIBGroup}
)
